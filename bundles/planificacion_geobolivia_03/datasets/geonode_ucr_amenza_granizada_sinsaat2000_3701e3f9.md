---
type: "Dataset"
title: "Preliminar de amenaza de granizo"
description: "Información geoespacial de la áreas aproximadas de amenaza de granizo, cuyo tipo de riesgo es independiente ya que se presenta de forma localizada, dependiendo de la intensidad y el tipo de granizo. Por ello se presenta la probabilidad de ocurrencia en días/año, siendo necesario el monitoreo contin…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ucr_amenza_granizada_sinsaat2000_3701e3f9"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ucr_amenza_granizada_sinsaat2000_3701e3f9)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ucr_amenza_granizada_sinsaat2000_3701e3f9/metadata.json"
    title: "Metadatos de geonode:ucr_amenza_granizada_sinsaat2000_3701e3f9 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ucr_amenza_granizada_sinsaat2000_3701e3f9/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Preliminar de amenaza de granizo"
    alt_label:
      - "geonode:ucr_amenza_granizada_sinsaat2000_3701e3f9"
      - "geodatosbolivia_planificacion_geobolivia_geonode_ucr_amenza_granizada_sinsaat2000_3701e3f9"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ucr_amenza_granizada_sinsaat2000_3701e3f9/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 160486
      sha256: "93ce09d9e34c87c8f84b850bcb86a47cccf7e43bc49174b35758862f8c9f7a39"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ucr_amenza_granizada_sinsaat2000_3701e3f9/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 354310
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ucr_amenza_granizada_sinsaat2000_3701e3f9/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 68944
      sha256: "3dd057bb7c65f33cb8a009aa97dd9f4b7b033df1706c2f6d614569fd6c012f13"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ucr_amenza_granizada_sinsaat2000_3701e3f9/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ucr_amenza_granizada_sinsaat2000_3701e3f9/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ucr_amenza_granizada_sinsaat2000_3701e3f9/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.643395, -22.904244, -57.452465, -9.672104]
---

# Preliminar de amenaza de granizo

Información geoespacial de la áreas aproximadas de amenaza de granizo, cuyo tipo de riesgo es independiente ya que se presenta de forma localizada, dependiendo de la intensidad y el tipo de granizo. Por ello se presenta la probabilidad de ocurrencia en días/año, siendo necesario el monitoreo continuo. Publicado en el Atlas de riesgo agropecuario y cambio climático por la Unidad de Contingencia Rural (UCR) con datos del Sistema Nacional de Seguridad Alimentaria Alerta Temprana - SINSAAT del año 2001 a escala 1:5500000.

## Ficha técnica

- **Capa original:** `geonode:ucr_amenza_granizada_sinsaat2000_3701e3f9`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_ucr_amenza_granizada_sinsaat2000_3701e3f9`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ucr_amenza_granizada_sinsaat2000_3701e3f9)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-69.643395, -22.904244, -57.452465, -9.672104]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ucr_amenza_granizada_sinsaat2000_3701e3f9/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ucr_amenza_granizada_sinsaat2000_3701e3f9) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ucr_amenza_granizada_sinsaat2000_3701e3f9`).
[^metadata]: Metadatos de geonode:ucr_amenza_granizada_sinsaat2000_3701e3f9 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ucr_amenza_granizada_sinsaat2000_3701e3f9/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ucr_amenza_granizada_sinsaat2000_3701e3f9/datapackage.json`).
