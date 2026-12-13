---
type: "Dataset"
title: "Viviendas Sociales Entregadas por Departamento desde 2006 al 2018, Bolivia"
description: "Información geoespacial que identifica un total de 151.058 viviendas entregadas en los 9 departamentos del país en 13 años de gestión desde el año 2006 al 2018: La Paz con 26.831, Santa Cruz 25.870, Cochabamba 21.119, Tarija 21.097, Chuquisaca 18.404, Potosí 13.274, Oruro 10.080, Beni 9.511 y Pando…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto_2006_2018_6ed74412"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto_2006_2018_6ed74412)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto_2006_2018_6ed74412/metadata.json"
    title: "Metadatos de geonode:viviendas_dpto_2006_2018_6ed74412 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto_2006_2018_6ed74412/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Viviendas Sociales Entregadas por Departamento desde 2006 al 2018, Bolivia"
    alt_label:
      - "geonode:viviendas_dpto_2006_2018_6ed74412"
      - "geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto_2006_2018_6ed74412"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto_2006_2018_6ed74412/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2837264
      sha256: "91a7cc14778fecf51cf44dcf8adfd05a92282278f1d5d136ca7393459d74cf6f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto_2006_2018_6ed74412/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9084617
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto_2006_2018_6ed74412/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 460733
      sha256: "aa574f7f0c89a8e4eac997583e5a5db82c3ec4c3a8e189c9950127a1f85510ef"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto_2006_2018_6ed74412/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto_2006_2018_6ed74412/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto_2006_2018_6ed74412/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -22.906568, -57.454433, -9.669633]
---

# Viviendas Sociales Entregadas por Departamento desde 2006 al 2018, Bolivia

Información geoespacial que identifica un total de 151.058 viviendas entregadas en los 9 departamentos del país en 13 años de gestión desde el año 2006 al 2018: La Paz con 26.831, Santa Cruz 25.870, Cochabamba 21.119, Tarija 21.097, Chuquisaca 18.404, Potosí 13.274, Oruro 10.080, Beni 9.511 y Pando 4.872, estas soluciones habitacionales mejoran la calidad de vida de la población boliviana. Los programas de viviendas sociales implementados son: El Programa de Vivienda Social y Solidaria (PVS) con un total de 53.227 viviendas concluidas, la Unidad Ejecutora de Viviendas de Emergencia (UEVE) con un total 1.066 viviendas y la Agencia Estatal de Vivienda con un total de 96.765 viviendas concluidas. Dato obtenido de Agencia Estatal de Viviendas a diciembre 2018.

## Ficha técnica

- **Capa original:** `geonode:viviendas_dpto_2006_2018_6ed74412`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto_2006_2018_6ed74412`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto_2006_2018_6ed74412)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-69.644827, -22.906568, -57.454433, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto_2006_2018_6ed74412/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto_2006_2018_6ed74412) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto_2006_2018_6ed74412`).
[^metadata]: Metadatos de geonode:viviendas_dpto_2006_2018_6ed74412 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto_2006_2018_6ed74412/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto_2006_2018_6ed74412/datapackage.json`).
