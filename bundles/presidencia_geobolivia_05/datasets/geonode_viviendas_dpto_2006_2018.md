---
type: "Dataset"
title: "Viviendas Sociales Entregadas por Departamento desde 2006 al 2018_ Bolivia"
description: "Este mapa identifica un total de 151.058 viviendas entregadas en los 9 departamentos del país en 13 años de gestión desde el año 2006 al 2018: La Paz con 26.831, Santa Cruz 25.870, Cochabamba 21.119, Tarija 21.097, Chuquisaca 18.404, Potosí 13.274, Oruro 10.080, Beni 9.511 y Pando 4.872, estas solu…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_viviendas_dpto_2006_2018"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_viviendas_dpto_2006_2018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_viviendas_dpto_2006_2018/metadata.json"
    title: "Metadatos de geonode:viviendas_dpto_2006_2018 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_viviendas_dpto_2006_2018/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Viviendas Sociales Entregadas por Departamento desde 2006 al 2018_ Bolivia"
    alt_label:
      - "geonode:viviendas_dpto_2006_2018"
      - "geodatosbolivia_presidencia_geobolivia_geonode_viviendas_dpto_2006_2018"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_viviendas_dpto_2006_2018/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4139773
      sha256: "c044c4d5bc578dceb53e92d7f1508dd865a8c83395da31284f089a004cafbcce"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_viviendas_dpto_2006_2018/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9084430
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_viviendas_dpto_2006_2018/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 460733
      sha256: "aa574f7f0c89a8e4eac997583e5a5db82c3ec4c3a8e189c9950127a1f85510ef"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_viviendas_dpto_2006_2018/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_viviendas_dpto_2006_2018/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_viviendas_dpto_2006_2018/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -22.906568, -57.454433, -9.669633]
---

# Viviendas Sociales Entregadas por Departamento desde 2006 al 2018_ Bolivia

Este mapa identifica un total de 151.058 viviendas entregadas en los 9 departamentos del país en 13 años de gestión desde el año 2006 al 2018: La Paz con 26.831, Santa Cruz 25.870, Cochabamba 21.119, Tarija 21.097, Chuquisaca 18.404, Potosí 13.274, Oruro 10.080, Beni 9.511 y Pando 4.872, estas soluciones habitacionales mejoran la calidad de vida de la población boliviana. Los programas de viviendas sociales implementados son: El Programa de Vivienda Social y Solidaria (PVS) con un total de 53.227 viviendas concluidas, la Unidad Ejecutora de Viviendas de Emergencia (UEVE) con un total 1.066 viviendas y la Agencia Estatal de Vivienda con un total de 96.765 viviendas concluidas. Dato obtenido de Agencia Estatal de Viviendas a diciembre 2018.

## Ficha técnica

- **Capa original:** `geonode:viviendas_dpto_2006_2018`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_viviendas_dpto_2006_2018`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_viviendas_dpto_2006_2018)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-69.644827, -22.906568, -57.454433, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_viviendas_dpto_2006_2018/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_viviendas_dpto_2006_2018) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_viviendas_dpto_2006_2018`).
[^metadata]: Metadatos de geonode:viviendas_dpto_2006_2018 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_viviendas_dpto_2006_2018/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_viviendas_dpto_2006_2018/datapackage.json`).
