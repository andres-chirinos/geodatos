---
type: "Dataset"
title: "Mapa Caminos principales y secundarios de Bolivia_ 2012"
description: "El mapa presenta información sobre los caminos principales y secundarios que se encuentran en el territorio Boliviano, nos muestra las rutas que existen, además podemos ver las conexiones que existen en cada departamento y como ser las rutas provinciales y también existen las rutas departamentales…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_caminos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_caminos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_caminos/metadata.json"
    title: "Metadatos de geonode:caminos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_caminos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Caminos principales y secundarios de Bolivia_ 2012"
    alt_label:
      - "geonode:caminos"
      - "geodatosbolivia_presidencia_geobolivia_geonode_caminos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_caminos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 63745134
      sha256: "f9382d1a02d869e0312667cfa4592371912a56b6db900a4ac3515b0f18d0755e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_caminos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 181550949
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_caminos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16872848
      sha256: "c13d630f77ec408bd063510c56a95db447726e1d54e00b7afc72b39328087940"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_caminos/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_caminos/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_caminos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.623095, -22.900834, -57.502823, -9.670199]
---

# Mapa Caminos principales y secundarios de Bolivia_ 2012

El mapa presenta información sobre los caminos principales y secundarios que se encuentran en el territorio Boliviano, nos muestra las rutas que existen, además podemos ver las conexiones que existen en cada departamento y como ser las rutas provinciales y también existen las rutas departamentales las cuales tienen conexión entre departamentos, nos muestra los principales flujos, lo cual indica que existe un mayor movimiento, mayores flujos, esto debido a diferentes factores tanto económicos como sociales, los cuales determinaran la construcción de una carretera principal como una secundaria esta información fue publicada por el Sistema Único Nacional de Información de la Tierra (SUNIT)

## Ficha técnica

- **Capa original:** `geonode:caminos`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_caminos`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_caminos)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 100125
- **Extensión WGS84:** `[-69.623095, -22.900834, -57.502823, -9.670199]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_caminos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_caminos) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_caminos`).
[^metadata]: Metadatos de geonode:caminos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_caminos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_caminos/datapackage.json`).
