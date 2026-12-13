---
type: "Dataset"
title: "Estaciones de Servicio para Provisión de Gasolina y Diesel habilitados por ANH Ciudad de La Paz, Bolivia 2019"
description: "El mapa muestra las 15 estaciones de servicio que habilito la Agencia Nacional de Hidrocarburos (ANH) en la ciudad de Nuestra Señora de La Paz, para la provisión de gasolina especial y diésel oil, este 20 de noviembre del presente año, las estaciones son: Volcán SRL, Uruguay, San Pedro, Cota Cota,…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estacion_servicio_clpz_20112019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_estacion_servicio_clpz_20112019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estacion_servicio_clpz_20112019/metadata.json"
    title: "Metadatos de geonode:estacion_servicio_clpz_20112019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estacion_servicio_clpz_20112019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estaciones de Servicio para Provisión de Gasolina y Diesel habilitados por ANH Ciudad de La Paz, Bolivia 2019"
    alt_label:
      - "geonode:estacion_servicio_clpz_20112019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_estacion_servicio_clpz_20112019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estacion_servicio_clpz_20112019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5330
      sha256: "2a40716aabd4b50ff8290e93dd071f390c66a7242288afd92b27404a4d35ea9d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estacion_servicio_clpz_20112019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7036
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estacion_servicio_clpz_20112019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18012
      sha256: "a5bda15afdeb9098f165a4cca6f92404bd3b7d0b7fe9f33b246630c1ff1d8387"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estacion_servicio_clpz_20112019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estacion_servicio_clpz_20112019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estacion_servicio_clpz_20112019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.15234, -16.54497, -68.06747, -16.48292]
---

# Estaciones de Servicio para Provisión de Gasolina y Diesel habilitados por ANH Ciudad de La Paz, Bolivia 2019

El mapa muestra las 15 estaciones de servicio que habilito la Agencia Nacional de Hidrocarburos (ANH) en la ciudad de Nuestra Señora de La Paz, para la provisión de gasolina especial y diésel oil, este 20 de noviembre del presente año, las estaciones son: Volcán SRL, Uruguay, San Pedro, Cota Cota, Lubrican, Cristo Auto Gas SRL, SAF Miraflores SRL, Kantuta, Tupac Katari SRL, Costanera, Carsur SRL, ESUR G.H.S Ltda, ACB Calacoto, Entre Ríos y BASSAM Ltda. La ANH recomienda el uso racional y que cada vehículo podrá cargar 100 Bolivianos en gasolina y 300 bolivianos en diésel una vez por semana, mientras se restablece las operaciones en la planta de Senkata y regularizar el aprovisionamiento. El mapa fue elaborado por GeoBolivia en base a los datos de la ANH, en fecha 21 de noviembre del 2019.

## Ficha técnica

- **Capa original:** `geonode:estacion_servicio_clpz_20112019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_estacion_servicio_clpz_20112019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estacion_servicio_clpz_20112019)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 15
- **Extensión WGS84:** `[-68.15234, -16.54497, -68.06747, -16.48292]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estacion_servicio_clpz_20112019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_estacion_servicio_clpz_20112019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estacion_servicio_clpz_20112019`).
[^metadata]: Metadatos de geonode:estacion_servicio_clpz_20112019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estacion_servicio_clpz_20112019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estacion_servicio_clpz_20112019/datapackage.json`).
