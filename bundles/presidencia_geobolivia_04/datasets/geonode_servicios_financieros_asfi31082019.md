---
type: "Dataset"
title: "Cobertura de Servicios Financieros por Municipio agosto 2019_ Bolivia"
description: "El mapa muestra la cobertura de servicios financieros por municipio en el territorio nacional hasta agosto del 2019, se tiene un total de 220 municipios con cobertura financiera, el 16% es \"Alta Cobertura\" con 55 municipios, el 22% es \"Media Cobertura\" con 74 municipios, el 27% es \"Baja Cobertura\"…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_servicios_financieros_asfi31082019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_servicios_financieros_asfi31082019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_servicios_financieros_asfi31082019/metadata.json"
    title: "Metadatos de geonode:servicios_financieros_asfi31082019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_servicios_financieros_asfi31082019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cobertura de Servicios Financieros por Municipio agosto 2019_ Bolivia"
    alt_label:
      - "geonode:servicios_financieros_asfi31082019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_servicios_financieros_asfi31082019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_servicios_financieros_asfi31082019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7718344
      sha256: "4064434f76504c7472870b05e9e1b8eb220b08c6c23c65e9db30739d170bcae6"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_servicios_financieros_asfi31082019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 20404473
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_servicios_financieros_asfi31082019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1151642
      sha256: "227a738c2e6c56d7a7d910e4582af68daf039aab17c1a77dd04a97e6a99c06a9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_servicios_financieros_asfi31082019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_servicios_financieros_asfi31082019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_servicios_financieros_asfi31082019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Cobertura de Servicios Financieros por Municipio agosto 2019_ Bolivia

El mapa muestra la cobertura de servicios financieros por municipio en el territorio nacional hasta agosto del 2019, se tiene un total de 220 municipios con cobertura financiera, el 16% es "Alta Cobertura" con 55 municipios, el 22% es "Media Cobertura" con 74 municipios, el 27% es "Baja Cobertura" con 91 municipios y el 35% es "Nula Cobertura" con 119 municipios. El 93% de la población boliviana cuenta con cobertura de servicios financieros, las cuentas de depósito se multiplicaron en 4,4 veces y el número de prestamos creció en 122%, existen 6.921 Puntos de Atención Financiera (PAF) compuestos por 3.634 sucursales, agencias y otros, y 3.287 cajeros automáticos (ATM) a nivel nacional. Los PAF mencionados brindan cobertura de servicios financieros al 65% del total de municipios, 40% más que la cobertura alcanzada en 2007 que llegaba al 25%. Entre los años 2007 y 2019 los PAF crecieron cerca de 4 veces en el área urbana y más de 5 veces en el área rural. Información obtenida de la Autoridad de Supervisión del Sistema Financiero (ASFI) al 16 de septiembre del 2019.

## Ficha técnica

- **Capa original:** `geonode:servicios_financieros_asfi31082019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_servicios_financieros_asfi31082019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_servicios_financieros_asfi31082019)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 340
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_servicios_financieros_asfi31082019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_servicios_financieros_asfi31082019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_servicios_financieros_asfi31082019`).
[^metadata]: Metadatos de geonode:servicios_financieros_asfi31082019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_servicios_financieros_asfi31082019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_servicios_financieros_asfi31082019/datapackage.json`).
