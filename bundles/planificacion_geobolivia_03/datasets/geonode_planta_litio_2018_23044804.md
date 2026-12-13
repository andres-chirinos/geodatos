---
type: "Dataset"
title: "Ubicación de Plantas (Llipi, La Palca y Tauca) (2018)"
description: "Localización de 3 plantas: Llipi, La Palca y Tauca, para la obtención de Litio, a cargo de los Yacimientos de Litio Bolivianos (YLB) que es una empresa estatal creada por Ley N° 928 del 27 de abril de 2017, es una entidad descentralizada dependiente del Ministerio de Energía, encargada de desarroll…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_planta_litio_2018_23044804"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_planta_litio_2018_23044804)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_planta_litio_2018_23044804/metadata.json"
    title: "Metadatos de geonode:planta_litio_2018_23044804 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_planta_litio_2018_23044804/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ubicación de Plantas (Llipi, La Palca y Tauca) (2018)"
    alt_label:
      - "geonode:planta_litio_2018_23044804"
      - "geodatosbolivia_planificacion_geobolivia_geonode_planta_litio_2018_23044804"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_planta_litio_2018_23044804/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4251
      sha256: "ca79fd65428a13b1fa0023c861390e89c3597b300dcd01d0bfc4ebdf3e616f88"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_planta_litio_2018_23044804/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2106
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_planta_litio_2018_23044804/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19354
      sha256: "d255f13d3a818aac467625d099401c151267979e11ccfb5aab8d1952422e647b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_planta_litio_2018_23044804/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_planta_litio_2018_23044804/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_planta_litio_2018_23044804/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.03162, -20.75734, -65.82577, -19.53483]
---

# Ubicación de Plantas (Llipi, La Palca y Tauca) (2018)

Localización de 3 plantas: Llipi, La Palca y Tauca, para la obtención de Litio, a cargo de los Yacimientos de Litio Bolivianos (YLB) que es una empresa estatal creada por Ley N° 928 del 27 de abril de 2017, es una entidad descentralizada dependiente del Ministerio de Energía, encargada de desarrollar los procesos de la química básica de los recursos evaporíticos con una participación 100% estatal, para la producción de: Cloruro de Litio, Sulfato de Litio, Hidróxido de Litio, Carbonato de Litio, Cloruro de Potasio, Nitrato de Potasio, y Sulfato de Potasio. Además de sales derivadas e intermedias y otros productos de los recursos evaporíticos, en toda su cadena productiva desde la prospección, explotación beneficio, industrialización y comercialización de productos finales con valor agregado. La misión es desarrollar tecnología en Bolivia para la industrialización de la salmuera de los salares de Bolivia, en particular el Litio; preparar técnicos y profesionales bolivianos en tratamiento, producción y comercialización de derivados de Litio, Potasio, Boro y Magnesio, además de otros productos de calidad competitiva y alto valor agregado. Desarrollar un complejo industrial nacional y público de química inorgánica basada en las salmueras de los salares del país. Información obtenida de Yacimientos de Litio Bolivianos (YLP) a julio 2018.

## Ficha técnica

- **Capa original:** `geonode:planta_litio_2018_23044804`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_planta_litio_2018_23044804`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_planta_litio_2018_23044804)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-68.03162, -20.75734, -65.82577, -19.53483]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_planta_litio_2018_23044804/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_planta_litio_2018_23044804) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_planta_litio_2018_23044804`).
[^metadata]: Metadatos de geonode:planta_litio_2018_23044804 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_planta_litio_2018_23044804/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_planta_litio_2018_23044804/datapackage.json`).
