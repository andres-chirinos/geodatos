---
type: "Dataset"
title: "BELGICA_GUARACACHI"
description: "Capa vectorial geonode:BELGICA_GUARACACHI de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_belgica_guaracachi"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_belgica_guaracachi)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_belgica_guaracachi/metadata.json"
    title: "Metadatos de geonode:BELGICA_GUARACACHI en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_belgica_guaracachi/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "BELGICA_GUARACACHI"
    alt_label:
      - "geonode:BELGICA_GUARACACHI"
      - "geodatosbolivia_mhe_geoportal_geonode_belgica_guaracachi"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_belgica_guaracachi/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9324
      sha256: "a7067ba24ec7db58fedb9007e2730700695c69bd93d7e28c99cfe3524c7c2820"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_belgica_guaracachi/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 31512
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_belgica_guaracachi/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26003
      sha256: "0fe5412787928657f96b1e478fa6179fd300081cd3b7b03119f9c0a6ae8bdb38"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_belgica_guaracachi/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_belgica_guaracachi/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_belgica_guaracachi/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.28134, -17.78875, -63.1262, -17.572512]
---

# BELGICA_GUARACACHI

Capa vectorial geonode:BELGICA_GUARACACHI de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:BELGICA_GUARACACHI`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_belgica_guaracachi`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_belgica_guaracachi)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 106
- **Extensión WGS84:** `[-63.28134, -17.78875, -63.1262, -17.572512]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_belgica_guaracachi/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_belgica_guaracachi) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_belgica_guaracachi`).
[^metadata]: Metadatos de geonode:BELGICA_GUARACACHI en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_belgica_guaracachi/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_belgica_guaracachi/datapackage.json`).
