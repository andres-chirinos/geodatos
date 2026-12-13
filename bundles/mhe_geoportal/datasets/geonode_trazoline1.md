---
type: "Dataset"
title: "Trazoline1"
description: "Capa vectorial geonode:Trazoline1 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_trazoline1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_trazoline1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trazoline1/metadata.json"
    title: "Metadatos de geonode:Trazoline1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trazoline1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Trazoline1"
    alt_label:
      - "geonode:Trazoline1"
      - "geodatosbolivia_mhe_geoportal_geonode_trazoline1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_trazoline1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1867
      sha256: "c3880b9ccc20dfb7a472b716212a245265bbec23140a1747627a8a35449297c4"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_trazoline1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 764
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_trazoline1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16976
      sha256: "e41053a44b967e15b9cacb68cefc1cbc3813d89f8afdf91ad5525f83cd8c44c7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trazoline1/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trazoline1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trazoline1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.786317, -17.170069, -65.772935, -17.157438]
---

# Trazoline1

Capa vectorial geonode:Trazoline1 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Trazoline1`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_trazoline1`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_trazoline1)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-65.786317, -17.170069, -65.772935, -17.157438]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trazoline1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_trazoline1) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_trazoline1`).
[^metadata]: Metadatos de geonode:Trazoline1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trazoline1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trazoline1/datapackage.json`).
