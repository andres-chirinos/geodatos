---
type: "Dataset"
title: "Organizaciones Territoriales de Base en el Municipio de Camiri - PTDI"
description: "El mapa muestra las Organizaciones Territoriales de Base - OTB en el Municipio de Camiri, según el PTDI 2021 - 2025"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_organizaciones_territoriales_de_ba_d38b722492b7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_organizaciones_territoriales_de_ba_d38b722492b7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_organizaciones_territoriales_de_base_en_el_munici_p01ra/metadata.json"
    title: "Metadatos de infospie:layer_organizaciones_territoriales_de_base_en_el_munici_p01ra en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_organizaciones_territoriales_de_base_en_el_munici_p01ra/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Organizaciones Territoriales de Base en el Municipio de Camiri - PTDI"
    alt_label:
      - "infospie:layer_organizaciones_territoriales_de_base_en_el_munici_p01ra"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_organizaciones_territoriales_de_ba_d38b722492b7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_organizaciones_territoriales_de_ba_d38b722492b7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15735
      sha256: "54cc6474a578a1abad16b3166fa3e6e49f7301572ade9a72d353fa3c360869e3"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_organizaciones_territoriales_de_ba_d38b722492b7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 43917
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_organizaciones_territoriales_de_ba_d38b722492b7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26727
      sha256: "a4d3a28fac400e7f3c00c12a38f192feb254aaf3f3f18deb027c1f084c2aa47c"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_organizaciones_territoriales_de_base_en_el_munici_p01ra/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_organizaciones_territoriales_de_base_en_el_munici_p01ra/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_organizaciones_territoriales_de_base_en_el_munici_p01ra/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.539112, -20.053544, -63.509353, -20.013498]
---

# Organizaciones Territoriales de Base en el Municipio de Camiri - PTDI

El mapa muestra las Organizaciones Territoriales de Base - OTB en el Municipio de Camiri, según el PTDI 2021 - 2025

## Ficha técnica

- **Capa original:** `infospie:layer_organizaciones_territoriales_de_base_en_el_munici_p01ra`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_organizaciones_territoriales_de_ba_d38b722492b7`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_organizaciones_territoriales_de_ba_d38b722492b7)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 37
- **Extensión WGS84:** `[-63.539112, -20.053544, -63.509353, -20.013498]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_organizaciones_territoriales_de_base_en_el_munici_p01ra/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_organizaciones_territoriales_de_ba_d38b722492b7) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_organizaciones_territoriales_de_ba_d38b722492b7`).
[^metadata]: Metadatos de infospie:layer_organizaciones_territoriales_de_base_en_el_munici_p01ra en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_organizaciones_territoriales_de_base_en_el_munici_p01ra/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_organizaciones_territoriales_de_base_en_el_munici_p01ra/datapackage.json`).
