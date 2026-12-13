---
type: "Dataset"
title: "altatension0"
description: "Capa vectorial geonode:altatension0 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_altatension0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_altatension0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_altatension0/metadata.json"
    title: "Metadatos de geonode:altatension0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_altatension0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "altatension0"
    alt_label:
      - "geonode:altatension0"
      - "geodatosbolivia_mhe_geoportal_geonode_altatension0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_altatension0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 43838
      sha256: "02b36e3136d2f940953327d983bc80d17d3d5fa7af0ad7e0aa965240c97df456"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_altatension0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 136358
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_altatension0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 45834
      sha256: "aab0e13b490f9ca6344a3d5a89931c8feee04b17438b8dd6c6a984722db876d9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_altatension0/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_altatension0/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_altatension0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.651722, -18.065602, -62.715684, -17.109766]
---

# altatension0

Capa vectorial geonode:altatension0 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:altatension0`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_altatension0`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_altatension0)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 234
- **Extensión WGS84:** `[-63.651722, -18.065602, -62.715684, -17.109766]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_altatension0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_altatension0) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_altatension0`).
[^metadata]: Metadatos de geonode:altatension0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_altatension0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_altatension0/datapackage.json`).
