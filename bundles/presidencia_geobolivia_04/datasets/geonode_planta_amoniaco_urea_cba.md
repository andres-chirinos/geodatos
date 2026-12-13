---
type: "Dataset"
title: "Mapa de Ubicación Planta de Amoniaco y Urea, Cochabamba - Bolivia 2018"
description: "El mapa muestra la localización de la Planta de Amoniaco y Urea en la localidad de Bulo Bulo, municipio de Entre Ríos, provincia Carrasco del Departamento de Cochabamba, esta a un altura de 341 metros sobre el nivel del mar, inicio de construcción noviembre 2012 y finalizado en septiembre 2017. La…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_planta_amoniaco_urea_cba"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_planta_amoniaco_urea_cba)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planta_amoniaco_urea_cba/metadata.json"
    title: "Metadatos de geonode:planta_amoniaco_urea_cba en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planta_amoniaco_urea_cba/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Ubicación Planta de Amoniaco y Urea, Cochabamba - Bolivia 2018"
    alt_label:
      - "geonode:planta_amoniaco_urea_cba"
      - "geodatosbolivia_presidencia_geobolivia_geonode_planta_amoniaco_urea_cba"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_planta_amoniaco_urea_cba/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3713
      sha256: "48616ae14ad2769bb505ee006ebfc705962df758cbc81c660adf1157a6884e13"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_planta_amoniaco_urea_cba/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 923
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_planta_amoniaco_urea_cba/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16834
      sha256: "26705143b7d3786067183931cb3c1e3c8351169d822bc1959f2f04532f941ffe"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planta_amoniaco_urea_cba/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planta_amoniaco_urea_cba/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planta_amoniaco_urea_cba/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.407773, -17.258967, -64.399249, -17.250906]
---

# Mapa de Ubicación Planta de Amoniaco y Urea, Cochabamba - Bolivia 2018

El mapa muestra la localización de la Planta de Amoniaco y Urea en la localidad de Bulo Bulo, municipio de Entre Ríos, provincia Carrasco del Departamento de Cochabamba, esta a un altura de 341 metros sobre el nivel del mar, inicio de construcción noviembre 2012 y finalizado en septiembre 2017. La primera Planta Petroquímica del país, construida por la empresa Surcoreana Samsung y constituye el primer proyecto de industrialización del gas natural boliviano, con una inversión de 953 millones de dólares, las operaciones de esta petroquímica gigante cambiará el agro y la economía. Tiene una capacidad de producción de 600.000 toneladas de urea al año, de las cuales, 15% abastecerá el mercado interno boliviano y el resto para exportación. La planta asentada en un área de 20 hectáreas, su estructura está dividida en tres; una dedicada a la planta de urea; otra a la de amoniaco, las que realizarán el proceso de transformación del gas en fertilizante; y una tercera para servicios auxiliares. Consumirá alrededor de 50 millones de metros cúbicos de gas natural por día para producir 2.100 toneladas métricas de urea granulada, con 1.200 toneladas de amoniaco. La Planta, a través de una combustión, obtendrá dióxido de carbono e hidrógeno del gas natural, y esos componentes se mezclarán con el aire bajo ciertas condiciones físico químicas que permitirán generar amoniaco, que es la materia prima para producir urea, de acuerdo a información de Yacimientos Petrolíferos Fiscales Bolivianos (YPFB). El producto de la urea es el fertilizante de mayor uso en el mundo, su contenido rico en nitrógeno permite el crecimiento de las plantas, ayuda a su nutrición y mejora el rendimiento de los distintos cultivos. Información obtenida de Yacimientos Petrolíferos Fiscales Bolivianos (YPFB) a noviembre del 2018.

## Ficha técnica

- **Capa original:** `geonode:planta_amoniaco_urea_cba`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_planta_amoniaco_urea_cba`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_planta_amoniaco_urea_cba)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.407773, -17.258967, -64.399249, -17.250906]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planta_amoniaco_urea_cba/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_planta_amoniaco_urea_cba) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_planta_amoniaco_urea_cba`).
[^metadata]: Metadatos de geonode:planta_amoniaco_urea_cba en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planta_amoniaco_urea_cba/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planta_amoniaco_urea_cba/datapackage.json`).
