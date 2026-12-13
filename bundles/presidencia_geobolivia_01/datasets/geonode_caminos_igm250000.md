---
type: "Dataset"
title: "Mapa de caminos de Bolivia - IGM escala 1:250.000"
description: "Este mapa muestra el conjunto de caminos que estructuran el territorio boliviano, digitalizado en el año 2003, en la sección de cartografía del Instituto Geográfico Militar – IGM Bolivia en base a mapas de presición de la carta nacional a escala 250000."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_caminos_igm250000"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_caminos_igm250000)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_caminos_igm250000/metadata.json"
    title: "Metadatos de geonode:caminos_igm250000 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_caminos_igm250000/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de caminos de Bolivia - IGM escala 1:250.000"
    alt_label:
      - "geonode:caminos_igm250000"
      - "geodatosbolivia_presidencia_geobolivia_geonode_caminos_igm250000"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_caminos_igm250000/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 52968633
      sha256: "b22d7cebf4bf3c631a4b5c0688bb605369287c0178196a6fa921e632fae662ee"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_caminos_igm250000/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 151090894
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_caminos_igm250000/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_caminos_igm250000/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_caminos_igm250000/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.622075, -22.897427, -57.464731, -9.934414]
---

# Mapa de caminos de Bolivia - IGM escala 1:250.000

Este mapa muestra el conjunto de caminos que estructuran el territorio boliviano, digitalizado en el año 2003, en la sección de cartografía del Instituto Geográfico Militar – IGM Bolivia en base a mapas de presición de la carta nacional a escala 250000.

## Ficha técnica

- **Capa original:** `geonode:caminos_igm250000`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_caminos_igm250000`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_caminos_igm250000)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:900913`
- **Número de entidades:** 45834
- **Extensión WGS84:** `[-69.622075, -22.897427, -57.464731, -9.934414]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_caminos_igm250000/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_caminos_igm250000) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_caminos_igm250000`).
[^metadata]: Metadatos de geonode:caminos_igm250000 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_caminos_igm250000/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_caminos_igm250000/datapackage.json`).
