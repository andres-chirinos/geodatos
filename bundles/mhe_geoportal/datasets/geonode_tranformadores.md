---
type: "Dataset"
title: "Tranformadores"
description: "Capa vectorial geonode:Tranformadores de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_tranformadores"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_tranformadores)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_tranformadores/metadata.json"
    title: "Metadatos de geonode:Tranformadores en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_tranformadores/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tranformadores"
    alt_label:
      - "geonode:Tranformadores"
      - "geodatosbolivia_mhe_geoportal_geonode_tranformadores"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_tranformadores/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 237457
      sha256: "32ad9474bdee57612b6801a3a9950720978f652cca2d3db9db8b9dd6a95704af"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_tranformadores/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3192539
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_tranformadores/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 94836
      sha256: "ab4c973f8f16a133281ebbe59639601c53b40f057daec21b70ff0af308bdb729"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_tranformadores/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_tranformadores/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_tranformadores/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.040921, -19.857005, -66.222801, -16.548522]
---

# Tranformadores

Capa vectorial geonode:Tranformadores de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Tranformadores`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_tranformadores`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_tranformadores)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2951
- **Extensión WGS84:** `[-69.040921, -19.857005, -66.222801, -16.548522]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_tranformadores/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_tranformadores) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_tranformadores`).
[^metadata]: Metadatos de geonode:Tranformadores en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_tranformadores/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_tranformadores/datapackage.json`).
