---
type: "Dataset"
title: "Sensibilidad al cambio climático en la Cuenca Coroico"
description: "El mapa muestra la Sensibilidad al cambio climático en la Cuenca Coroico. Este mapa, al enfocarse en la sensibilidad de los ecosistemas, complementa la información del mapa anterior sobre exposición a riesgos. Mientras que el mapa anterior identificaba las zonas con mayor probabilidad de sufrir imp…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_sensibilidad_al_cambio_climatico_e_cb0a83febae4"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_sensibilidad_al_cambio_climatico_e_cb0a83febae4)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sensibilidad_al_cambio_climatico_en_la_cuenca_cor_296ta/metadata.json"
    title: "Metadatos de infospie:layer_sensibilidad_al_cambio_climatico_en_la_cuenca_cor_296ta en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sensibilidad_al_cambio_climatico_en_la_cuenca_cor_296ta/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Sensibilidad al cambio climático en la Cuenca Coroico"
    alt_label:
      - "infospie:layer_sensibilidad_al_cambio_climatico_en_la_cuenca_cor_296ta"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_sensibilidad_al_cambio_climatico_e_cb0a83febae4"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_sensibilidad_al_cambio_climatico_e_cb0a83febae4/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 275070
      sha256: "fc4943fa33055f135c6e5e226ce883bde62b5534fcd88576737a6ad458991e3e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_sensibilidad_al_cambio_climatico_e_cb0a83febae4/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1119344
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_sensibilidad_al_cambio_climatico_e_cb0a83febae4/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 162008
      sha256: "421c9924a1af8a22ee1d13ebb60b444db15c53813421747c81c749c60a7dee7b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sensibilidad_al_cambio_climatico_en_la_cuenca_cor_296ta/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sensibilidad_al_cambio_climatico_en_la_cuenca_cor_296ta/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sensibilidad_al_cambio_climatico_en_la_cuenca_cor_296ta/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.538229, -16.420851, -67.227291, -15.102888]
---

# Sensibilidad al cambio climático en la Cuenca Coroico

El mapa muestra la Sensibilidad al cambio climático en la Cuenca Coroico. Este mapa, al enfocarse en la sensibilidad de los ecosistemas, complementa la información del mapa anterior sobre exposición a riesgos. Mientras que el mapa anterior identificaba las zonas con mayor probabilidad de sufrir impactos, este mapa identifica las zonas cuyos ecosistemas son más vulnerables a esos impactos.
Tipuani y Teoponte destacan por su alta sensibilidad, lo que significa que sus ecosistemas tienen una menor capacidad de adaptación al cambio climático. Esto podría traducirse en mayores impactos en la biodiversidad, los recursos hídricos y los servicios ecosistémicos 
que estos municipios proveen.
Coripata y Coroico muestran una menor sensibilidad, lo que sugiere una mayor resiliencia de sus ecosistemas

## Ficha técnica

- **Capa original:** `infospie:layer_sensibilidad_al_cambio_climatico_en_la_cuenca_cor_296ta`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_sensibilidad_al_cambio_climatico_e_cb0a83febae4`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_sensibilidad_al_cambio_climatico_e_cb0a83febae4)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 260
- **Extensión WGS84:** `[-68.538229, -16.420851, -67.227291, -15.102888]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sensibilidad_al_cambio_climatico_en_la_cuenca_cor_296ta/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_sensibilidad_al_cambio_climatico_e_cb0a83febae4) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_sensibilidad_al_cambio_climatico_e_cb0a83febae4`).
[^metadata]: Metadatos de infospie:layer_sensibilidad_al_cambio_climatico_en_la_cuenca_cor_296ta en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sensibilidad_al_cambio_climatico_en_la_cuenca_cor_296ta/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sensibilidad_al_cambio_climatico_en_la_cuenca_cor_296ta/datapackage.json`).
