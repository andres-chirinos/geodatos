---
type: "Dataset"
title: "Media_Ten_2021"
description: "Capa vectorial geonode:Media_Ten_2021 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_media_ten_2021"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_media_ten_2021)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_media_ten_2021/metadata.json"
    title: "Metadatos de geonode:Media_Ten_2021 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_media_ten_2021/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Media_Ten_2021"
    alt_label:
      - "geonode:Media_Ten_2021"
      - "geodatosbolivia_mhe_geoportal_geonode_media_ten_2021"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_media_ten_2021/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16776484
      sha256: "bcb70d73fb793b4db6ad425b7991b6502a6f84d67e708403f78a5eee1d43c72d"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_media_ten_2021/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 44525499
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_media_ten_2021/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3635791
      sha256: "9ffd5263ef6442a0d6dc9e75df886714b3f50b8f34df5064462a4e12d7574406"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_media_ten_2021/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_media_ten_2021/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_media_ten_2021/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.603847, -22.865041, -57.700456, -10.522061]
---

# Media_Ten_2021

Capa vectorial geonode:Media_Ten_2021 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Media_Ten_2021`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_media_ten_2021`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_media_ten_2021)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 133
- **Extensión WGS84:** `[-69.603847, -22.865041, -57.700456, -10.522061]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_media_ten_2021/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_media_ten_2021) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_media_ten_2021`).
[^metadata]: Metadatos de geonode:Media_Ten_2021 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_media_ten_2021/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_media_ten_2021/datapackage.json`).
