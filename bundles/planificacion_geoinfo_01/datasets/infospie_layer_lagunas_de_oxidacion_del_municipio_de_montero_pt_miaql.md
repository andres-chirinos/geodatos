---
type: "Dataset"
title: "Lagunas de Oxidación del Municipio de Montero - PTDI"
description: "El mapa muestra las lagunas de oxidación en el municipio de Montero, según el PTDI 2021 - 2025. Estas lagunas son excavaciones poco profundas que albergan una población microbiana compuesta por bacterias, algas y protozoos, que trabajan en simbiosis para eliminar patógenos, sólidos en suspensión y…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_lagunas_de_oxidacion_del_municipio_375eaf97c007"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_lagunas_de_oxidacion_del_municipio_375eaf97c007)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lagunas_de_oxidacion_del_municipio_de_montero_pt_miaql/metadata.json"
    title: "Metadatos de infospie:layer_lagunas_de_oxidacion_del_municipio_de_montero__pt_miaql en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lagunas_de_oxidacion_del_municipio_de_montero_pt_miaql/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Lagunas de Oxidación del Municipio de Montero - PTDI"
    alt_label:
      - "infospie:layer_lagunas_de_oxidacion_del_municipio_de_montero__pt_miaql"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_lagunas_de_oxidacion_del_municipio_375eaf97c007"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_lagunas_de_oxidacion_del_municipio_375eaf97c007/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3831
      sha256: "4a92c2008457fd6230d9209be8e352b838c6df7c80b06f94b3e694b179c19d6f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_lagunas_de_oxidacion_del_municipio_375eaf97c007/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3921
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_lagunas_de_oxidacion_del_municipio_375eaf97c007/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17613
      sha256: "0dd44084c23ad4df677f9c869cac9671e62e869c7ca1ed1e0221d6bba2363800"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lagunas_de_oxidacion_del_municipio_de_montero_pt_miaql/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lagunas_de_oxidacion_del_municipio_de_montero_pt_miaql/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lagunas_de_oxidacion_del_municipio_de_montero_pt_miaql/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.274141, -17.297823, -63.25602, -17.273729]
---

# Lagunas de Oxidación del Municipio de Montero - PTDI

El mapa muestra las lagunas de oxidación en el municipio de Montero, según el PTDI 2021 - 2025. Estas lagunas son excavaciones poco profundas que albergan una población microbiana compuesta por bacterias, algas y protozoos, que trabajan en simbiosis para eliminar patógenos, sólidos en suspensión y materia orgánica de aguas residuales. Este método es fácil y eficiente para tratar aguas del alcantarillado sanitario.

## Ficha técnica

- **Capa original:** `infospie:layer_lagunas_de_oxidacion_del_municipio_de_montero__pt_miaql`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_lagunas_de_oxidacion_del_municipio_375eaf97c007`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_lagunas_de_oxidacion_del_municipio_375eaf97c007)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-63.274141, -17.297823, -63.25602, -17.273729]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lagunas_de_oxidacion_del_municipio_de_montero_pt_miaql/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_lagunas_de_oxidacion_del_municipio_375eaf97c007) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_lagunas_de_oxidacion_del_municipio_375eaf97c007`).
[^metadata]: Metadatos de infospie:layer_lagunas_de_oxidacion_del_municipio_de_montero__pt_miaql en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lagunas_de_oxidacion_del_municipio_de_montero_pt_miaql/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lagunas_de_oxidacion_del_municipio_de_montero_pt_miaql/datapackage.json`).
