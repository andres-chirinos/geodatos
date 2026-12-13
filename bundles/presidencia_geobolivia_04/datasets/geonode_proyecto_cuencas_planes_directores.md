---
type: "Dataset"
title: "Proyectos Planes Directores de Cuencas_ Bolivia 2018"
description: "El mapa muestra las 7 cuencas de los Planes Directores a nivel Bolivia. El agua como recurso estratégico, depende del manejo sustentable que se desarrolle dentro una cuenca. Ahora bien, la complejidad y heterogeneidad de las cuencas debe establecer nuevos mecanismos de planificación y gestión, en e…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyecto_cuencas_planes_directores"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_proyecto_cuencas_planes_directores)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyecto_cuencas_planes_directores/metadata.json"
    title: "Metadatos de geonode:proyecto_cuencas_planes_directores en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyecto_cuencas_planes_directores/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos Planes Directores de Cuencas_ Bolivia 2018"
    alt_label:
      - "geonode:proyecto_cuencas_planes_directores"
      - "geodatosbolivia_presidencia_geobolivia_geonode_proyecto_cuencas_planes_directores"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyecto_cuencas_planes_directores/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2948060
      sha256: "1f4e4b9e0e251b76fc0618f4ae437f1994578e83ea66a048491d8b84af058844"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyecto_cuencas_planes_directores/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6181253
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyecto_cuencas_planes_directores/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 267138
      sha256: "12f3d82d7d4da4e0db6fe9980734a7e18d2ff3857bc8783fbaf43651b6ef8f3d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyecto_cuencas_planes_directores/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyecto_cuencas_planes_directores/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyecto_cuencas_planes_directores/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.231555, -22.062101, -62.472788, -15.924169]
---

# Proyectos Planes Directores de Cuencas_ Bolivia 2018

El mapa muestra las 7 cuencas de los Planes Directores a nivel Bolivia. El agua como recurso estratégico, depende del manejo sustentable que se desarrolle dentro una cuenca. Ahora bien, la complejidad y heterogeneidad de las cuencas debe establecer nuevos mecanismos de planificación y gestión, en este sentido los Planes Directores de Cuencas (PDCs), permite abordar esta situación desde una perspectiva más integral. Escala 1:100.000.

## Ficha técnica

- **Capa original:** `geonode:proyecto_cuencas_planes_directores`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_proyecto_cuencas_planes_directores`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyecto_cuencas_planes_directores)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-69.231555, -22.062101, -62.472788, -15.924169]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyecto_cuencas_planes_directores/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_proyecto_cuencas_planes_directores) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyecto_cuencas_planes_directores`).
[^metadata]: Metadatos de geonode:proyecto_cuencas_planes_directores en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyecto_cuencas_planes_directores/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyecto_cuencas_planes_directores/datapackage.json`).
