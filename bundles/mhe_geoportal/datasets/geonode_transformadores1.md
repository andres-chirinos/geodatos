---
type: "Dataset"
title: "TRANSFORMADORES1"
description: "Capa vectorial geonode:TRANSFORMADORES1 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mhe_geoportal"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_transformadores1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_transformadores1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transformadores1/metadata.json"
    title: "Metadatos de geonode:TRANSFORMADORES1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transformadores1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "TRANSFORMADORES1"
    alt_label:
      - "geonode:TRANSFORMADORES1"
      - "geodatosbolivia_mhe_geoportal_geonode_transformadores1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_transformadores1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 164426
      sha256: "129b8e50f62fa524c4f5c8c9364cbf389b6de18ef6ba6d5e6053ca014f4bc914"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_transformadores1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1355852
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_transformadores1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 120727
      sha256: "0577a662bde8c09a05f4c4ca3ca3a1615fcac6cd575e0bfc9f36ff026031d5b5"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mhe_geoportal.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transformadores1/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transformadores1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transformadores1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.568312, -20.569889, -63.745672, -18.43659]
---

# TRANSFORMADORES1

Capa vectorial geonode:TRANSFORMADORES1 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:TRANSFORMADORES1`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_transformadores1`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_transformadores1)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2903
- **Extensión WGS84:** `[-65.568312, -20.569889, -63.745672, -18.43659]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transformadores1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_transformadores1) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_transformadores1`).
[^metadata]: Metadatos de geonode:TRANSFORMADORES1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transformadores1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transformadores1/datapackage.json`).
