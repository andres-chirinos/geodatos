---
type: "Dataset"
title: "Cobertura de Servicios Financieros por Municipio a Diciembre 2007_ Bolivia"
description: "El mapa muestra la cobertura de servicios financieros por municipio en el territorio nacional hasta diciembre del año 2007, donde se observa 79 municipios con cobertura financiera (color verde) y 260 con nula cobertura financiera, la cobertura financiera en ese tiempo alcanzaba al 25%. Información…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_servicios_financieros_asfi_2007"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_servicios_financieros_asfi_2007)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_servicios_financieros_asfi_2007/metadata.json"
    title: "Metadatos de geonode:servicios_financieros_asfi_2007 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_servicios_financieros_asfi_2007/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cobertura de Servicios Financieros por Municipio a Diciembre 2007_ Bolivia"
    alt_label:
      - "geonode:servicios_financieros_asfi_2007"
      - "geodatosbolivia_presidencia_geobolivia_geonode_servicios_financieros_asfi_2007"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_servicios_financieros_asfi_2007/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8177776
      sha256: "473f9f0e5252fedb48588db22334bcbfa71c1bf6f0ba943bba983be355a42b03"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_servicios_financieros_asfi_2007/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 21885712
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_servicios_financieros_asfi_2007/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1184234
      sha256: "a55cd6624fa7d488634be40477137473dfa8274413238001d544c5ecf8b68e79"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_servicios_financieros_asfi_2007/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_servicios_financieros_asfi_2007/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_servicios_financieros_asfi_2007/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Cobertura de Servicios Financieros por Municipio a Diciembre 2007_ Bolivia

El mapa muestra la cobertura de servicios financieros por municipio en el territorio nacional hasta diciembre del año 2007, donde se observa 79 municipios con cobertura financiera (color verde) y 260 con nula cobertura financiera, la cobertura financiera en ese tiempo alcanzaba al 25%. Información obtenida de la Autoridad de Supervisión del Sistema Financiero (ASFI) al 16 de septiembre del 2019.

## Ficha técnica

- **Capa original:** `geonode:servicios_financieros_asfi_2007`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_servicios_financieros_asfi_2007`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_servicios_financieros_asfi_2007)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 344
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_servicios_financieros_asfi_2007/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_servicios_financieros_asfi_2007) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_servicios_financieros_asfi_2007`).
[^metadata]: Metadatos de geonode:servicios_financieros_asfi_2007 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_servicios_financieros_asfi_2007/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_servicios_financieros_asfi_2007/datapackage.json`).
