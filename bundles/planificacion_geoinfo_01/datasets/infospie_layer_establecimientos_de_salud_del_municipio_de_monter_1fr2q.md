---
type: "Dataset"
title: "Establecimientos de Salud del Municipio de Montero - PTDI"
description: "El mapa presenta la distribución de las diferentes categorías de establecimientos de salud en el municipio de Montero, según el PTDI 2021 - 2025"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_salud_del_muni_caef1d0c952d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_salud_del_muni_caef1d0c952d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_establecimientos_de_salud_del_municipio_de_monter_1fr2q/metadata.json"
    title: "Metadatos de infospie:layer_establecimientos_de_salud_del_municipio_de_monter_1fr2q en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_establecimientos_de_salud_del_municipio_de_monter_1fr2q/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Establecimientos de Salud del Municipio de Montero - PTDI"
    alt_label:
      - "infospie:layer_establecimientos_de_salud_del_municipio_de_monter_1fr2q"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_salud_del_muni_caef1d0c952d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_salud_del_muni_caef1d0c952d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4526
      sha256: "d73716db2564ee161228cdf37590a295e12d51aa3df2e57acb6ab1c22c19ff94"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_salud_del_muni_caef1d0c952d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5316
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_salud_del_muni_caef1d0c952d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18703
      sha256: "61ed376678632cb8c20243f955828e91948a5fe60a6de229f6c2e44e6c49a3cf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_establecimientos_de_salud_del_municipio_de_monter_1fr2q/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_establecimientos_de_salud_del_municipio_de_monter_1fr2q/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_establecimientos_de_salud_del_municipio_de_monter_1fr2q/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.266216, -17.392932, -63.213773, -17.319811]
---

# Establecimientos de Salud del Municipio de Montero - PTDI

El mapa presenta la distribución de las diferentes categorías de establecimientos de salud en el municipio de Montero, según el PTDI 2021 - 2025

## Ficha técnica

- **Capa original:** `infospie:layer_establecimientos_de_salud_del_municipio_de_monter_1fr2q`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_salud_del_muni_caef1d0c952d`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_salud_del_muni_caef1d0c952d)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12
- **Extensión WGS84:** `[-63.266216, -17.392932, -63.213773, -17.319811]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_establecimientos_de_salud_del_municipio_de_monter_1fr2q/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_salud_del_muni_caef1d0c952d) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_salud_del_muni_caef1d0c952d`).
[^metadata]: Metadatos de infospie:layer_establecimientos_de_salud_del_municipio_de_monter_1fr2q en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_establecimientos_de_salud_del_municipio_de_monter_1fr2q/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_establecimientos_de_salud_del_municipio_de_monter_1fr2q/datapackage.json`).
