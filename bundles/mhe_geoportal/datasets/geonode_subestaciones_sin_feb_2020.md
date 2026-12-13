---
type: "Dataset"
title: "Subestaciones_SIN_Feb_2020"
description: "Capa vectorial geonode:Subestaciones_SIN_Feb_2020 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_subestaciones_sin_feb_2020"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_subestaciones_sin_feb_2020)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_subestaciones_sin_feb_2020/metadata.json"
    title: "Metadatos de geonode:Subestaciones_SIN_Feb_2020 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_subestaciones_sin_feb_2020/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Subestaciones_SIN_Feb_2020"
    alt_label:
      - "geonode:Subestaciones_SIN_Feb_2020"
      - "geodatosbolivia_mhe_geoportal_geonode_subestaciones_sin_feb_2020"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_subestaciones_sin_feb_2020/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14312
      sha256: "c780f409b9ba46a4dfd3bf2b8c78b76c7f72fd273e8ec928cc3481265ee2d36c"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_subestaciones_sin_feb_2020/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 54934
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_subestaciones_sin_feb_2020/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28002
      sha256: "2bfd92081ff75ecf0562f4a5aeabb4a6e7492cfc536323eb1253dfe849e472c0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_subestaciones_sin_feb_2020/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_subestaciones_sin_feb_2020/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_subestaciones_sin_feb_2020/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.034084, -22.067686, -62.641788, -13.747522]
---

# Subestaciones_SIN_Feb_2020

Capa vectorial geonode:Subestaciones_SIN_Feb_2020 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Subestaciones_SIN_Feb_2020`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_subestaciones_sin_feb_2020`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_subestaciones_sin_feb_2020)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 208
- **Extensión WGS84:** `[-69.034084, -22.067686, -62.641788, -13.747522]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_subestaciones_sin_feb_2020/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_subestaciones_sin_feb_2020) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_subestaciones_sin_feb_2020`).
[^metadata]: Metadatos de geonode:Subestaciones_SIN_Feb_2020 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_subestaciones_sin_feb_2020/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_subestaciones_sin_feb_2020/datapackage.json`).
