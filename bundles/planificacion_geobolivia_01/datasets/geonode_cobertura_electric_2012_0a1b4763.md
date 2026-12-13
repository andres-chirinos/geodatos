---
type: "Dataset"
title: "Cobertura Municipal de Energía eléctrica Censo 2012, Bolivia"
description: "Cobertura del Servicio de Energía Eléctrica de Bolivia a nivel Municipal elaborado a partir de los datos oficiales del Censo Nacional de Población y Vivienda 2012, publicados por el Instituto Nacional de Estadística INE. HOGARES CON ELECTRICIDAD: Hogares que cuentan con energía eléctrica por: Red d…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cobertura_electric_2012_0a1b4763"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cobertura_electric_2012_0a1b4763)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cobertura_electric_2012_0a1b4763/metadata.json"
    title: "Metadatos de geonode:cobertura_electric_2012_0a1b4763 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cobertura_electric_2012_0a1b4763/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cobertura Municipal de Energía eléctrica Censo 2012, Bolivia"
    alt_label:
      - "geonode:cobertura_electric_2012_0a1b4763"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cobertura_electric_2012_0a1b4763"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cobertura_electric_2012_0a1b4763/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7750292
      sha256: "8e31099d7b27dcaf9eed6e235f92318246b3e21d311c1eb242e80b0e31474dd5"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cobertura_electric_2012_0a1b4763/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25044027
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cobertura_electric_2012_0a1b4763/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1998210
      sha256: "a35169c8c5c7f84dc18ce4d8a3dca5dff17e86efb3ff383975a9a0459e174ffd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cobertura_electric_2012_0a1b4763/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cobertura_electric_2012_0a1b4763/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cobertura_electric_2012_0a1b4763/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -22.906568, -57.454433, -9.669633]
---

# Cobertura Municipal de Energía eléctrica Censo 2012, Bolivia

Cobertura del Servicio de Energía Eléctrica de Bolivia a nivel Municipal elaborado a partir de los datos oficiales del Censo Nacional de Población y Vivienda 2012, publicados por el Instituto Nacional de Estadística INE. HOGARES CON ELECTRICIDAD: Hogares que cuentan con energía eléctrica por: Red de empresa eléctrica (servicio público), Motor propio, Panel Solar u Otra fuente no especificada. HOGARES SIN ELECTRICIDAD: Hogares que no cuentan con energía eléctrica. COBERTURA DEL SERVICIO ENERGÍA ELÉCTRICA: Porcentaje de Hogares con Electricidad sobre el total de Hogares. Los datos están municipales están desagradados por áreas Urbana y Rural. Información obtenida del Ministerio de Energías.

## Ficha técnica

- **Capa original:** `geonode:cobertura_electric_2012_0a1b4763`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cobertura_electric_2012_0a1b4763`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cobertura_electric_2012_0a1b4763)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 484
- **Extensión WGS84:** `[-69.644827, -22.906568, -57.454433, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cobertura_electric_2012_0a1b4763/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cobertura_electric_2012_0a1b4763) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cobertura_electric_2012_0a1b4763`).
[^metadata]: Metadatos de geonode:cobertura_electric_2012_0a1b4763 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cobertura_electric_2012_0a1b4763/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cobertura_electric_2012_0a1b4763/datapackage.json`).
