---
type: "Dataset"
title: "Cobertura Municipal de Energía Eléctrica Censo 2012_ Bolivia"
description: "El mapa muestra la Cobertura del Servicio de Energía Eléctrica de Bolivia a nivel Municipal elaborado a partir de los datos oficiales del Censo Nacional de Población y Vivienda 2012, publicados por el Instituto Nacional de Estadística INE. HOGARES CON ELECTRICIDAD: Hogares que cuentan con energía e…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cobertura_electric_2012"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cobertura_electric_2012)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cobertura_electric_2012/metadata.json"
    title: "Metadatos de geonode:cobertura_electric_2012 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cobertura_electric_2012/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cobertura Municipal de Energía Eléctrica Censo 2012_ Bolivia"
    alt_label:
      - "geonode:cobertura_electric_2012"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cobertura_electric_2012"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cobertura_electric_2012/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9709876
      sha256: "31027ecc0fef72883186d01ad80bd0385684e2d2758adb2a29118f84553b8d78"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cobertura_electric_2012/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25036875
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cobertura_electric_2012/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1998210
      sha256: "a35169c8c5c7f84dc18ce4d8a3dca5dff17e86efb3ff383975a9a0459e174ffd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cobertura_electric_2012/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cobertura_electric_2012/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cobertura_electric_2012/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -22.906568, -57.454433, -9.669633]
---

# Cobertura Municipal de Energía Eléctrica Censo 2012_ Bolivia

El mapa muestra la Cobertura del Servicio de Energía Eléctrica de Bolivia a nivel Municipal elaborado a partir de los datos oficiales del Censo Nacional de Población y Vivienda 2012, publicados por el Instituto Nacional de Estadística INE. HOGARES CON ELECTRICIDAD: Hogares que cuentan con energía eléctrica por: Red de empresa eléctrica (servicio público), Motor propio, Panel Solar u Otra fuente no especificada. HOGARES SIN ELECTRICIDAD: Hogares que no cuentan con energía eléctrica. COBERTURA DEL SERVICIO ENERGÍA ELÉCTRICA: Porcentaje de Hogares con Electricidad sobre el total de Hogares. Los datos están municipales están desagradados por áreas Urbana y Rural. Información obtenida del Ministerio de Energías.

## Ficha técnica

- **Capa original:** `geonode:cobertura_electric_2012`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cobertura_electric_2012`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cobertura_electric_2012)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 484
- **Extensión WGS84:** `[-69.644827, -22.906568, -57.454433, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cobertura_electric_2012/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cobertura_electric_2012) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cobertura_electric_2012`).
[^metadata]: Metadatos de geonode:cobertura_electric_2012 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cobertura_electric_2012/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cobertura_electric_2012/datapackage.json`).
