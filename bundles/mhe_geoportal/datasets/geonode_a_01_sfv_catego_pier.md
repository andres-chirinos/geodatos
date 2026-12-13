---
type: "Dataset"
title: "a__01_SFV_catego_PIER"
description: "Capa vectorial geonode:a__01_SFV_catego_PIER de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_a_01_sfv_catego_pier"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_a_01_sfv_catego_pier)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_a_01_sfv_catego_pier/metadata.json"
    title: "Metadatos de geonode:a__01_SFV_catego_PIER en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_a_01_sfv_catego_pier/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-09-19T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "a__01_SFV_catego_PIER"
    alt_label:
      - "geonode:a__01_SFV_catego_PIER"
      - "geodatosbolivia_mhe_geoportal_geonode_a_01_sfv_catego_pier"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_a_01_sfv_catego_pier/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3288023
      sha256: "6c98e9c91cf7b12d1e0c533add31bae2e45b873c55f48e492a330e5c622e6a1e"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_a_01_sfv_catego_pier/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 49863641
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_a_01_sfv_catego_pier/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2151956
      sha256: "91c67eb52e7644f92b29836824eee37009f54c592984837712476a28a6680c3c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_a_01_sfv_catego_pier/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_a_01_sfv_catego_pier/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_a_01_sfv_catego_pier/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.5422, -22.8895, -57.5068, -9.7161]
---

# a__01_SFV_catego_PIER

Capa vectorial geonode:a__01_SFV_catego_PIER de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:a__01_SFV_catego_PIER`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_a_01_sfv_catego_pier`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_a_01_sfv_catego_pier)[^archive]
- **Fecha de archivado:** `2026-09-19`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 114478
- **Extensión WGS84:** `[-69.5422, -22.8895, -57.5068, -9.7161]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_a_01_sfv_catego_pier/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_a_01_sfv_catego_pier) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_a_01_sfv_catego_pier`).
[^metadata]: Metadatos de geonode:a__01_SFV_catego_PIER en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_a_01_sfv_catego_pier/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_a_01_sfv_catego_pier/datapackage.json`).
