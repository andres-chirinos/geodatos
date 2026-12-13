---
type: "Dataset"
title: "Subestaciones_SIN_Feb_2019"
description: "Capa vectorial geonode:Subestaciones_SIN_Feb_2019 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_subestaciones_sin_feb_2019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_subestaciones_sin_feb_2019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_subestaciones_sin_feb_2019/metadata.json"
    title: "Metadatos de geonode:Subestaciones_SIN_Feb_2019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_subestaciones_sin_feb_2019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Subestaciones_SIN_Feb_2019"
    alt_label:
      - "geonode:Subestaciones_SIN_Feb_2019"
      - "geodatosbolivia_mhe_geoportal_geonode_subestaciones_sin_feb_2019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_subestaciones_sin_feb_2019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15720
      sha256: "90977e9c8da31d006894af5e13a2913e62c4be20adc47670f42325f2418c1a57"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_subestaciones_sin_feb_2019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 65314
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_subestaciones_sin_feb_2019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28251
      sha256: "61c54da801d5fed88ecb6696799416fabc1f6b209a966b0de287e4e4f37b8bd0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_subestaciones_sin_feb_2019/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_subestaciones_sin_feb_2019/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_subestaciones_sin_feb_2019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.034084, -22.067686, -62.641788, -13.747522]
---

# Subestaciones_SIN_Feb_2019

Capa vectorial geonode:Subestaciones_SIN_Feb_2019 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Subestaciones_SIN_Feb_2019`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_subestaciones_sin_feb_2019`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_subestaciones_sin_feb_2019)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 246
- **Extensión WGS84:** `[-69.034084, -22.067686, -62.641788, -13.747522]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_subestaciones_sin_feb_2019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_subestaciones_sin_feb_2019) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_subestaciones_sin_feb_2019`).
[^metadata]: Metadatos de geonode:Subestaciones_SIN_Feb_2019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_subestaciones_sin_feb_2019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_subestaciones_sin_feb_2019/datapackage.json`).
