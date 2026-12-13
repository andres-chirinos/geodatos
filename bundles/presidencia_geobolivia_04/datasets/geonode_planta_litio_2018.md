---
type: "Dataset"
title: "Mapa de Ubicación de Plantas (Llipi, La Palca y Tauca) Yacimientos de Litio Bolivianos, 2018"
description: "El mapa muestra la localización de 3 plantas: Llipi, La Palca y Tauca, para la obtención de Litio, a cargo de los Yacimientos de Litio Bolivianos (YLB) que es una empresa estatal creada por Ley N° 928 del 27 de abril de 2017, es una entidad descentralizada dependiente del Ministerio de Energía, enc…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_planta_litio_2018"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_planta_litio_2018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planta_litio_2018/metadata.json"
    title: "Metadatos de geonode:planta_litio_2018 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planta_litio_2018/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Ubicación de Plantas (Llipi, La Palca y Tauca) Yacimientos de Litio Bolivianos, 2018"
    alt_label:
      - "geonode:planta_litio_2018"
      - "geodatosbolivia_presidencia_geobolivia_geonode_planta_litio_2018"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_planta_litio_2018/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4123
      sha256: "b5f4bc8375649d2ead90f0a69f4f38b2ca8ac78ef1caa3ada77185ffc2857fba"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_planta_litio_2018/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2054
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_planta_litio_2018/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19354
      sha256: "d255f13d3a818aac467625d099401c151267979e11ccfb5aab8d1952422e647b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planta_litio_2018/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planta_litio_2018/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planta_litio_2018/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.03162, -20.75734, -65.82577, -19.53483]
---

# Mapa de Ubicación de Plantas (Llipi, La Palca y Tauca) Yacimientos de Litio Bolivianos, 2018

El mapa muestra la localización de 3 plantas: Llipi, La Palca y Tauca, para la obtención de Litio, a cargo  de los Yacimientos de Litio Bolivianos (YLB) que es una empresa estatal creada por Ley N° 928 del 27 de abril de 2017, es una entidad descentralizada dependiente del Ministerio de Energía, encargada de desarrollar los procesos de la química básica de los recursos evaporíticos con una participación 100% estatal, para la producción de: Cloruro de Litio, Sulfato de Litio, Hidróxido de Litio, Carbonato de Litio, Cloruro de Potasio, Nitrato de Potasio, y Sulfato de Potasio. Además de sales derivadas e intermedias y otros productos de los recursos evaporíticos, en toda su cadena productiva desde la prospección, explotación beneficio, industrialización y comercialización de productos finales con valor agregado. La misión  es desarrollar tecnología en Bolivia para la industrialización de la salmuera de los salares de Bolivia, en particular el Litio; preparar técnicos y profesionales bolivianos en tratamiento, producción y comercialización de derivados de Litio, Potasio, Boro y Magnesio, además de otros productos de calidad competitiva y alto valor agregado. Desarrollar un complejo industrial nacional y público de química inorgánica basada en las salmueras de los salares del país. Información obtenida de Yacimientos de Litio Bolivianos (YLP) a julio 2018.

## Ficha técnica

- **Capa original:** `geonode:planta_litio_2018`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_planta_litio_2018`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_planta_litio_2018)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-68.03162, -20.75734, -65.82577, -19.53483]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planta_litio_2018/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_planta_litio_2018) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_planta_litio_2018`).
[^metadata]: Metadatos de geonode:planta_litio_2018 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planta_litio_2018/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planta_litio_2018/datapackage.json`).
