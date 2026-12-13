---
type: "Dataset"
title: "Hogares con Servicio de Electricidad 2017, Bolivia"
description: "Información geoespacial del porcentaje de hogares que disponen de energía eléctrica dentro de la vivienda, a nivel departamental, siendo con mayor porcentaje: Santa Cruz, La Paz, Tarija, Oruro y Beni. Fue elaborado por el Instituto Nacional de Estadística con información de las Encuestas de Hogares…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_hogar_electricidad2017_e34b0eb1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_hogar_electricidad2017_e34b0eb1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hogar_electricidad2017_e34b0eb1/metadata.json"
    title: "Metadatos de geonode:hogar_electricidad2017_e34b0eb1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hogar_electricidad2017_e34b0eb1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Hogares con Servicio de Electricidad 2017, Bolivia"
    alt_label:
      - "geonode:hogar_electricidad2017_e34b0eb1"
      - "geodatosbolivia_planificacion_geobolivia_geonode_hogar_electricidad2017_e34b0eb1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_hogar_electricidad2017_e34b0eb1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1450435
      sha256: "24dabb32ceaccea4e2c49694c9f4fad1ddd37cca6a6a7a0ba785b3d0423ccfe6"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_hogar_electricidad2017_e34b0eb1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4248617
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_hogar_electricidad2017_e34b0eb1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 180329
      sha256: "dceab8427181af3bc8b557e896bdac8469380064ca4be36bfe0ef6f624d58907"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hogar_electricidad2017_e34b0eb1/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hogar_electricidad2017_e34b0eb1/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hogar_electricidad2017_e34b0eb1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Hogares con Servicio de Electricidad 2017, Bolivia

Información geoespacial del porcentaje de hogares que disponen de energía eléctrica dentro de la vivienda, a nivel departamental, siendo con mayor porcentaje: Santa Cruz, La Paz, Tarija, Oruro y Beni. Fue elaborado por el Instituto Nacional de Estadística con información de las Encuestas de Hogares 2017

## Ficha técnica

- **Capa original:** `geonode:hogar_electricidad2017_e34b0eb1`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_hogar_electricidad2017_e34b0eb1`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_hogar_electricidad2017_e34b0eb1)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hogar_electricidad2017_e34b0eb1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_hogar_electricidad2017_e34b0eb1) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_hogar_electricidad2017_e34b0eb1`).
[^metadata]: Metadatos de geonode:hogar_electricidad2017_e34b0eb1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hogar_electricidad2017_e34b0eb1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hogar_electricidad2017_e34b0eb1/datapackage.json`).
