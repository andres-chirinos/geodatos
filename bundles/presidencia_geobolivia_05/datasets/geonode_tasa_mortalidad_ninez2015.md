---
type: "Dataset"
title: "Tasa de Mortalidad en la Niñez 2010-2015_ Bolivia"
description: "Este mapa muestra el número de niños que fallecen antes de cumplir los primeros cinco años de vida, por cada 1.000 nacidos vivos durante un año determinado. Solo 4 departamentos presentan porcentajes bajos menores a 42%, existe una reducción en relación a la Tasa de Mortalidad en la Niñez periodo 2…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tasa_mortalidad_ninez2015"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_tasa_mortalidad_ninez2015)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasa_mortalidad_ninez2015/metadata.json"
    title: "Metadatos de geonode:tasa_mortalidad_ninez2015 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasa_mortalidad_ninez2015/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tasa de Mortalidad en la Niñez 2010-2015_ Bolivia"
    alt_label:
      - "geonode:tasa_mortalidad_ninez2015"
      - "geodatosbolivia_presidencia_geobolivia_geonode_tasa_mortalidad_ninez2015"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tasa_mortalidad_ninez2015/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2012274
      sha256: "ea29e0675c5547041847843a80d48c899148641d3b3359f44c0e317dc873fd62"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tasa_mortalidad_ninez2015/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4248507
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tasa_mortalidad_ninez2015/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 180067
      sha256: "7594bfcecf07369d946556ded2f039e475333712511b94a3a0f3023822519dfe"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasa_mortalidad_ninez2015/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasa_mortalidad_ninez2015/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasa_mortalidad_ninez2015/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Tasa de Mortalidad en la Niñez 2010-2015_ Bolivia

Este mapa muestra el número de niños que fallecen antes de cumplir los primeros cinco años de vida, por cada 1.000 nacidos vivos durante un año determinado. Solo 4 departamentos presentan porcentajes bajos menores a 42%, existe una reducción en relación a la Tasa de Mortalidad en la Niñez periodo 2000-2010. Elaborado con datos del Instituto Nacional de Estadística. Se usaron proyecciones de la Población por Departamentos, según Sexo y Grupos de Edad, 2000-2030, provistos por el INE-UNFPA-CEPAL.

## Ficha técnica

- **Capa original:** `geonode:tasa_mortalidad_ninez2015`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_tasa_mortalidad_ninez2015`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tasa_mortalidad_ninez2015)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasa_mortalidad_ninez2015/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_tasa_mortalidad_ninez2015) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tasa_mortalidad_ninez2015`).
[^metadata]: Metadatos de geonode:tasa_mortalidad_ninez2015 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasa_mortalidad_ninez2015/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasa_mortalidad_ninez2015/datapackage.json`).
