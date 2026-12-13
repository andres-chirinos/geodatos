---
type: "Dataset"
title: "Mapa de ecorregiones de Bolivia - FAN 2003"
description: "El mapa presenta las diferentes ecoregiones de Bolivia en función de las características de comunidades naturales que comparten taxa, dinámicas ecológicas y condiciones ambientales, tienen una mayor interrelación e interdependencia biológica y ecológica entre sí, que con las comunidades que se encu…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ecoregiones_fan"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ecoregiones_fan)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ecoregiones_fan/metadata.json"
    title: "Metadatos de geonode:ecoregiones_fan en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ecoregiones_fan/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de ecorregiones de Bolivia - FAN 2003"
    alt_label:
      - "geonode:ecoregiones_fan"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ecoregiones_fan"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ecoregiones_fan/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18641411
      sha256: "4599d55dc28e94969eb28ca85ab389a27209b5e5d178a1a5078a4b9458930df9"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ecoregiones_fan/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 54875458
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ecoregiones_fan/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3518948
      sha256: "40b57cc55ac0cabb46247586fac933480a1c199f7f9e95be098200624a09685c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ecoregiones_fan/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ecoregiones_fan/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ecoregiones_fan/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.649732, -22.902938, -57.45065, -9.665572]
---

# Mapa de ecorregiones de Bolivia - FAN 2003

El mapa presenta las diferentes ecoregiones de Bolivia en función de las características de comunidades naturales que comparten taxa, dinámicas ecológicas y condiciones ambientales, tienen una mayor interrelación e interdependencia biológica y ecológica entre sí, que con las comunidades que se encuentran fuera de ella, además muestra patrones comunes para la producción de biomasa, incluyendo la forestal y la agropecuaria. Diferenciando tres regiones/pisos altitudinales principales: 1) Tierras Bajas con cinco ecorregiones, 2) Vertiente Oriental Andina (Pisos Andinos; incluyendo Valles interandinos) con cinco ecorregiones, y 3) las Cordilleras Altas y el Altiplano con dos ecorregiones. Elaborado por la Fundación de Amigos por la Naturaleza en el año 2003.

## Ficha técnica

- **Capa original:** `geonode:ecoregiones_fan`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ecoregiones_fan`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ecoregiones_fan)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 24
- **Extensión WGS84:** `[-69.649732, -22.902938, -57.45065, -9.665572]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ecoregiones_fan/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ecoregiones_fan) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ecoregiones_fan`).
[^metadata]: Metadatos de geonode:ecoregiones_fan en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ecoregiones_fan/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ecoregiones_fan/datapackage.json`).
