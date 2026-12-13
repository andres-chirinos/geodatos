---
type: "Dataset"
title: "Lugares Turísticos de Bolivia (2019)"
description: "Información geoespacial de la localización de 28 lugares turísticos que se hallan en el Estado Plurinacional de Bolivia, distribuidos en 8 departamentos estos sitios son: Tupiza, Coroico, Rurrenabaque, Tarabuco, Copacabana, Isla del Sol, Villazón, Chochis, Roboré, Samaipata, Cotagaita, Bermejo, Pad…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lugar_turistico_2019_a97eae99"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lugar_turistico_2019_a97eae99)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lugar_turistico_2019_a97eae99/metadata.json"
    title: "Metadatos de geonode:lugar_turistico_2019_a97eae99 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lugar_turistico_2019_a97eae99/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Lugares Turísticos de Bolivia (2019)"
    alt_label:
      - "geonode:lugar_turistico_2019_a97eae99"
      - "geodatosbolivia_planificacion_geobolivia_geonode_lugar_turistico_2019_a97eae99"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lugar_turistico_2019_a97eae99/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4573
      sha256: "7eb70ba4aa178c7306dea8a2a50ea76b7080bcdcd456adc65b7a46334cc1301a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lugar_turistico_2019_a97eae99/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8666
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lugar_turistico_2019_a97eae99/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20018
      sha256: "e01ca7fe54cbbf46e99d2d4891970e9a16128396db272f85afa8132808660014"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lugar_turistico_2019_a97eae99/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lugar_turistico_2019_a97eae99/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lugar_turistico_2019_a97eae99/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.178898, -22.729511, -59.595265, -14.233086]
---

# Lugares Turísticos de Bolivia (2019)

Información geoespacial de la localización de 28 lugares turísticos que se hallan en el Estado Plurinacional de Bolivia, distribuidos en 8 departamentos estos sitios son: Tupiza, Coroico, Rurrenabaque, Tarabuco, Copacabana, Isla del Sol, Villazón, Chochis, Roboré, Samaipata, Cotagaita, Bermejo, Padcaya, Tarija, Santiago de Chiquitos, Tiawanacu, La Paz, Sucre, Cochabamba, Vallegrande, Potosí, Uyuni, Yacuiba, Madidi, Oruro, Espejillos, Santa Cruz. Bolivia es un país con mucho potencial turístico, que cuenta con variados atractivos turísticos, debido a su diversa cultura, regiones geográficas, rica historia y gastronomía. Información actualizada a enero del 2019.

## Ficha técnica

- **Capa original:** `geonode:lugar_turistico_2019_a97eae99`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_lugar_turistico_2019_a97eae99`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lugar_turistico_2019_a97eae99)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 28
- **Extensión WGS84:** `[-69.178898, -22.729511, -59.595265, -14.233086]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lugar_turistico_2019_a97eae99/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lugar_turistico_2019_a97eae99) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lugar_turistico_2019_a97eae99`).
[^metadata]: Metadatos de geonode:lugar_turistico_2019_a97eae99 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lugar_turistico_2019_a97eae99/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lugar_turistico_2019_a97eae99/datapackage.json`).
