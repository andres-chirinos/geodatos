---
type: "Dataset"
title: "Caudal Especifico por Unidad Hidrografica (Balance Hidrico 1980-2020)"
description: "El caudal específico por unidad hidrográfica en Bolivia representa el volumen de agua que fluye por una sección transversal de un río, por unidad de tiempo y por unidad de área de la unidad hidrográfica. Es decir, indica la cantidad de agua que aporta cada kilómetro cuadrado de una cuenca a un río…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_caudal_especifico_por_unidad_hidro_9ebc6be93e9e"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_caudal_especifico_por_unidad_hidro_9ebc6be93e9e)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_caudal_especifico_por_unidad_hidrografica_balance_qqzwz/metadata.json"
    title: "Metadatos de infospie:layer_caudal_especifico_por_unidad_hidrografica_balance_qqzwz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_caudal_especifico_por_unidad_hidrografica_balance_qqzwz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Caudal Especifico por Unidad Hidrografica (Balance Hidrico 1980-2020)"
    alt_label:
      - "infospie:layer_caudal_especifico_por_unidad_hidrografica_balance_qqzwz"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_caudal_especifico_por_unidad_hidro_9ebc6be93e9e"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_caudal_especifico_por_unidad_hidro_9ebc6be93e9e/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 24945115
      sha256: "bb357adfd36cf9eeff79d813a945bc90ee3d2f4001e04161d66544f15b93bc18"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_caudal_especifico_por_unidad_hidro_9ebc6be93e9e/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 84809429
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_caudal_especifico_por_unidad_hidro_9ebc6be93e9e/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3795340
      sha256: "dcd9dc24f4ac80d04832771a38143de24bed998f6ac97712e86fc646ec116dbc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_caudal_especifico_por_unidad_hidrografica_balance_qqzwz/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_caudal_especifico_por_unidad_hidrografica_balance_qqzwz/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_caudal_especifico_por_unidad_hidrografica_balance_qqzwz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644412, -22.898048, -57.454434, -9.669633]
---

# Caudal Especifico por Unidad Hidrografica (Balance Hidrico 1980-2020)

El caudal específico por unidad hidrográfica en Bolivia representa el volumen de agua que fluye por una sección transversal de un río, por unidad de tiempo y por unidad de área de la unidad hidrográfica. Es decir, indica la cantidad de agua que aporta cada kilómetro cuadrado de una cuenca a un río determinado. El mapa muestra el Caudal especifico (l/s/km2) para el periodo hidrológico 1980-2020. Se observa que en la Macrocuenca Endorreica el Caudal especifico (l/s/km2) es bajo ubicándose entre 0.2 Y 2.8 con un promedio cercano al 1.0. Por su parte, en la Macrocuenca Amazónica el Caudal especifico (l/s/km2) es más bien alto con valores entre 0.8 y 51.5 con un promedio cercano al 15.0. Finalmente, en la Macrocuenca de La Plata el Caudal especifico (l/s/km2) varía entre 0.8 y 16 con un promedio aproximado del 5.0.

## Ficha técnica

- **Capa original:** `infospie:layer_caudal_especifico_por_unidad_hidrografica_balance_qqzwz`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_caudal_especifico_por_unidad_hidro_9ebc6be93e9e`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_caudal_especifico_por_unidad_hidro_9ebc6be93e9e)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 804
- **Extensión WGS84:** `[-69.644412, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_caudal_especifico_por_unidad_hidrografica_balance_qqzwz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_caudal_especifico_por_unidad_hidro_9ebc6be93e9e) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_caudal_especifico_por_unidad_hidro_9ebc6be93e9e`).
[^metadata]: Metadatos de infospie:layer_caudal_especifico_por_unidad_hidrografica_balance_qqzwz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_caudal_especifico_por_unidad_hidrografica_balance_qqzwz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_caudal_especifico_por_unidad_hidrografica_balance_qqzwz/datapackage.json`).
