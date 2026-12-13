---
type: "Dataset"
title: "Hogares con Servicio de Electricidad 2011, Bolivia"
description: "Información geoespacial del porcentaje de hogares que disponen de energía eléctrica dentro de la vivienda, a nivel departamental, los de mayor porcentaje son: Santa Cruz, Cochabamba y La Paz, fue elaborado por el Instituto Nacional de Estadística con información de las Encuestas de Hogares 2011."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_hogar_electricidad2011_3431eb37"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_hogar_electricidad2011_3431eb37)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hogar_electricidad2011_3431eb37/metadata.json"
    title: "Metadatos de geonode:hogar_electricidad2011_3431eb37 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hogar_electricidad2011_3431eb37/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Hogares con Servicio de Electricidad 2011, Bolivia"
    alt_label:
      - "geonode:hogar_electricidad2011_3431eb37"
      - "geodatosbolivia_planificacion_geobolivia_geonode_hogar_electricidad2011_3431eb37"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_hogar_electricidad2011_3431eb37/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1450447
      sha256: "79a53d8e876d30a49e5de8d75cee2642f6552b6e057f9364a5f2de3747ab30a9"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_hogar_electricidad2011_3431eb37/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4248619
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_hogar_electricidad2011_3431eb37/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 180205
      sha256: "d4b0ffe1c55cb59adcac367b83367044b1ad18023e49fac3f482080f31a9ebac"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hogar_electricidad2011_3431eb37/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hogar_electricidad2011_3431eb37/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hogar_electricidad2011_3431eb37/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Hogares con Servicio de Electricidad 2011, Bolivia

Información geoespacial del porcentaje de hogares que disponen de energía eléctrica dentro de la vivienda, a nivel departamental, los de mayor porcentaje son: Santa Cruz, Cochabamba y La Paz, fue elaborado por el Instituto Nacional de Estadística con información de las Encuestas de Hogares 2011.

## Ficha técnica

- **Capa original:** `geonode:hogar_electricidad2011_3431eb37`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_hogar_electricidad2011_3431eb37`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_hogar_electricidad2011_3431eb37)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hogar_electricidad2011_3431eb37/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_hogar_electricidad2011_3431eb37) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_hogar_electricidad2011_3431eb37`).
[^metadata]: Metadatos de geonode:hogar_electricidad2011_3431eb37 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hogar_electricidad2011_3431eb37/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hogar_electricidad2011_3431eb37/datapackage.json`).
