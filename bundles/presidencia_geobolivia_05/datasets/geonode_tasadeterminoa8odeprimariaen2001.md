---
type: "Dataset"
title: "Tasa de termino a 8vo de primaria (en %) Bolivia_ 2001"
description: "Presenta la tasa de género de termino a 8º de primaria, identificada por municipio. Identificando el porcentaje de niños por municipio que para el 2001 culminaron de cursar el 8vo de primaria. Este indicador, representa la vulnerabilidad por factores inherentes al sistema educativo: condiciones de…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tasadeterminoa8odeprimariaen2001"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_tasadeterminoa8odeprimariaen2001)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasadeterminoa8odeprimariaen2001/metadata.json"
    title: "Metadatos de geonode:tasadeterminoa8odeprimariaen2001 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasadeterminoa8odeprimariaen2001/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tasa de termino a 8vo de primaria (en %) Bolivia_ 2001"
    alt_label:
      - "geonode:tasadeterminoa8odeprimariaen2001"
      - "geodatosbolivia_presidencia_geobolivia_geonode_tasadeterminoa8odeprimariaen2001"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tasadeterminoa8odeprimariaen2001/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9530489
      sha256: "7dc7a38b7c09762c983a8feeb28b9d8fc9524139ff6bc284bf884cef59551ac3"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tasadeterminoa8odeprimariaen2001/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24553721
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tasadeterminoa8odeprimariaen2001/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2013814
      sha256: "202cb4ac8cf243c4cb54d012ca16651efb71f4b658cbdb97f179ca59597164d5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasadeterminoa8odeprimariaen2001/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasadeterminoa8odeprimariaen2001/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasadeterminoa8odeprimariaen2001/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644955, -22.907245, -57.454433, -9.670213]
---

# Tasa de termino a 8vo de primaria (en %) Bolivia_ 2001

Presenta la tasa de género de termino a 8º de primaria, identificada por municipio. Identificando el porcentaje de niños por municipio que para el 2001 culminaron de cursar el 8vo de primaria. Este indicador, representa la vulnerabilidad por factores inherentes al sistema educativo: condiciones de oferta educativa, maestros, infraestructura, materiales, contexto socioeconómico de las regiones y disponibilidad de ingresos de los hogares. Elaborado por la Unidad de Análisis de Políticas Sociales y Económicas en 2006.

## Ficha técnica

- **Capa original:** `geonode:tasadeterminoa8odeprimariaen2001`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_tasadeterminoa8odeprimariaen2001`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tasadeterminoa8odeprimariaen2001)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 334
- **Extensión WGS84:** `[-69.644955, -22.907245, -57.454433, -9.670213]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasadeterminoa8odeprimariaen2001/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_tasadeterminoa8odeprimariaen2001) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tasadeterminoa8odeprimariaen2001`).
[^metadata]: Metadatos de geonode:tasadeterminoa8odeprimariaen2001 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasadeterminoa8odeprimariaen2001/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasadeterminoa8odeprimariaen2001/datapackage.json`).
