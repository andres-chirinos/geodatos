---
type: "Dataset"
title: "Red de Alcantarillado Pluvial del Municipio de Montero - PTDI"
description: "El mapa describe la red de alcantarillado pluvial del municipio de Montero, según el PTDI 2021 - 2025."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_de_alcantarillado_pluvial_del_bbf36e746149"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_red_de_alcantarillado_pluvial_del_bbf36e746149)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_de_alcantarillado_pluvial_del_municipio_de_mo_g6mu8/metadata.json"
    title: "Metadatos de infospie:layer_red_de_alcantarillado_pluvial_del_municipio_de_mo_g6mu8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_de_alcantarillado_pluvial_del_municipio_de_mo_g6mu8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red de Alcantarillado Pluvial del Municipio de Montero - PTDI"
    alt_label:
      - "infospie:layer_red_de_alcantarillado_pluvial_del_municipio_de_mo_g6mu8"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_red_de_alcantarillado_pluvial_del_bbf36e746149"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_de_alcantarillado_pluvial_del_bbf36e746149/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3706
      sha256: "0c5569c82801e0017e0e6b3c6378648066b59f02dbccf60337942c7b77c520e8"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_de_alcantarillado_pluvial_del_bbf36e746149/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2323
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_de_alcantarillado_pluvial_del_bbf36e746149/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19065
      sha256: "20bd0a7a51f32939e71d41faebbafaf9fe1cd546f5a1934a08dc78d43dac4be8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_de_alcantarillado_pluvial_del_municipio_de_mo_g6mu8/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_de_alcantarillado_pluvial_del_municipio_de_mo_g6mu8/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_de_alcantarillado_pluvial_del_municipio_de_mo_g6mu8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.290499, -17.373347, -63.233054, -17.289804]
---

# Red de Alcantarillado Pluvial del Municipio de Montero - PTDI

El mapa describe la red de alcantarillado pluvial del municipio de Montero, según el PTDI 2021 - 2025.

## Ficha técnica

- **Capa original:** `infospie:layer_red_de_alcantarillado_pluvial_del_municipio_de_mo_g6mu8`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_red_de_alcantarillado_pluvial_del_bbf36e746149`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_de_alcantarillado_pluvial_del_bbf36e746149)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-63.290499, -17.373347, -63.233054, -17.289804]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_de_alcantarillado_pluvial_del_municipio_de_mo_g6mu8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_red_de_alcantarillado_pluvial_del_bbf36e746149) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_de_alcantarillado_pluvial_del_bbf36e746149`).
[^metadata]: Metadatos de infospie:layer_red_de_alcantarillado_pluvial_del_municipio_de_mo_g6mu8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_de_alcantarillado_pluvial_del_municipio_de_mo_g6mu8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_de_alcantarillado_pluvial_del_municipio_de_mo_g6mu8/datapackage.json`).
