---
type: "Dataset"
title: "Eventos y Daños en Municipios por lluvias_ 07 febrero 2019_ Bolivia"
description: "El mapa muestra los eventos y daños producidos por lluvias fuertes en 26 municipios en 8 departamentos: La Paz, Beni, Santa Cruz, Chuquisaca, Tarija, Cochabamba, Oruro y Potosí, reportados hasta el 07 de febrero del presente año, estos eventos corresponden a: Inundación, Deslizamientos, Riadas, Des…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_eventos_mdef_07022019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_eventos_mdef_07022019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_eventos_mdef_07022019/metadata.json"
    title: "Metadatos de geonode:municipios_eventos_mdef_07022019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_eventos_mdef_07022019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Eventos y Daños en Municipios por lluvias_ 07 febrero 2019_ Bolivia"
    alt_label:
      - "geonode:municipios_eventos_mdef_07022019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_municipios_eventos_mdef_07022019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_eventos_mdef_07022019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1273054
      sha256: "4363e1881526c47290998d48a562cea1776bd208a29e13242bec2f55be8b2699"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_eventos_mdef_07022019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2495888
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_eventos_mdef_07022019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 106289
      sha256: "31cb5dfd317a2a52872dc39ef3573f4c1894f23e167c63a8f3e0502690222f31"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_eventos_mdef_07022019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_eventos_mdef_07022019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_eventos_mdef_07022019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.519522, -22.56565, -62.807479, -12.003533]
---

# Eventos y Daños en Municipios por lluvias_ 07 febrero 2019_ Bolivia

El mapa muestra los eventos y daños producidos por lluvias fuertes en 26 municipios en 8 departamentos: La Paz, Beni, Santa Cruz, Chuquisaca, Tarija, Cochabamba, Oruro y Potosí, reportados hasta el 07 de febrero del presente año, estos eventos corresponden a: Inundación, Deslizamientos, Riadas, Desbordes, Lluvias, Granizadas, los daños son a: Viviendas, Cultivos, Caminos e Infraestructuras. Información obtenida del reporte diario nacional de alerta de riesgos y afectación SINAGER-SAT Nº 19 del Viceministerio de Defensa Civil, a 07 de febrero del 2019.

## Ficha técnica

- **Capa original:** `geonode:municipios_eventos_mdef_07022019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_municipios_eventos_mdef_07022019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_eventos_mdef_07022019)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 26
- **Extensión WGS84:** `[-68.519522, -22.56565, -62.807479, -12.003533]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_eventos_mdef_07022019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_eventos_mdef_07022019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_eventos_mdef_07022019`).
[^metadata]: Metadatos de geonode:municipios_eventos_mdef_07022019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_eventos_mdef_07022019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_eventos_mdef_07022019/datapackage.json`).
