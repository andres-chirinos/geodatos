---
type: "Dataset"
title: "Mapa de riesgo de inundación en el departamento de Santa Cruz, Bolivia 2011"
description: "Este mapa representa el riesgo de inundación, que como resultado de lluvias intensas o continuas, al sobrepasar la capacidad de retención del suelo y de los cauces, se producen desbordes e inundación de terrenos planos adyacentes a los cursos del agua, las inundaciones se presentan ocasionalmente e…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_riesgo_inundacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_riesgo_inundacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_inundacion/metadata.json"
    title: "Metadatos de geonode:riesgo_inundacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_inundacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de riesgo de inundación en el departamento de Santa Cruz, Bolivia 2011"
    alt_label:
      - "geonode:riesgo_inundacion"
      - "geodatosbolivia_presidencia_geobolivia_geonode_riesgo_inundacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_riesgo_inundacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2707045
      sha256: "4c03555d22ea2e2d0319fcff5047e7d21c1d3491a4ea7d71ef65d49c1417a207"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_riesgo_inundacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15834598
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_riesgo_inundacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1024576
      sha256: "5fcae605f69dd8676e00b394eb4e7045cbd0ac2ee6000dd655130953dd4f28c2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_inundacion/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_inundacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_inundacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.841335, -20.445272, -57.696711, -13.488571]
---

# Mapa de riesgo de inundación en el departamento de Santa Cruz, Bolivia 2011

Este mapa representa el riesgo de inundación, que como resultado de lluvias intensas o continuas, al sobrepasar la capacidad de retención del suelo y de los cauces, se producen desbordes e inundación de terrenos planos adyacentes a los cursos del agua, las inundaciones se presentan ocasionalmente en los ríos de la cordillera Oriental  en los municipios de Saipina (Río Comarapa), Comarapa (Chorro Negro Arriba), Vallegrande (La Ciénaga). Elaborado por el Plan de Ordenamiento Territorial en el Departamento de Santa Cruz en el año 2011 a escala 1:100000.

## Ficha técnica

- **Capa original:** `geonode:riesgo_inundacion`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_riesgo_inundacion`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_riesgo_inundacion)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1892
- **Extensión WGS84:** `[-64.841335, -20.445272, -57.696711, -13.488571]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_inundacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_riesgo_inundacion) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_riesgo_inundacion`).
[^metadata]: Metadatos de geonode:riesgo_inundacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_inundacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_inundacion/datapackage.json`).
