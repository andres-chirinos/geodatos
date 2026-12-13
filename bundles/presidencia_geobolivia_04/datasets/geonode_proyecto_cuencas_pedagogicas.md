---
type: "Dataset"
title: "Cuencas Pedagógicas a nivel Bolivia en el marco del PNC_ 2017"
description: "El mapa muestra las 13 cuencas hidrográficas en el territorio nacional. El Programa Intercultural de Cuencas Pedagógicas se encuentra enmarcado el Plan Nacional de Cuencas (PNC) instrumento de planificación desde el cual se ejecutan proyectos de Gestión Integrada de Recursos Hídricos y Manejo Integ…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyecto_cuencas_pedagogicas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_proyecto_cuencas_pedagogicas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyecto_cuencas_pedagogicas/metadata.json"
    title: "Metadatos de geonode:proyecto_cuencas_pedagogicas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyecto_cuencas_pedagogicas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cuencas Pedagógicas a nivel Bolivia en el marco del PNC_ 2017"
    alt_label:
      - "geonode:proyecto_cuencas_pedagogicas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_proyecto_cuencas_pedagogicas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyecto_cuencas_pedagogicas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 149060
      sha256: "0ff0b5cc0b7188a2ed911d967adf70cd34a53013f39a823f6f5924268a3f7c0e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyecto_cuencas_pedagogicas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 358448
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyecto_cuencas_pedagogicas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 30852
      sha256: "01ff80dd0b4fdc64c0393bdaa3750cbe2a66a35b966ad6a79885df07e4d80e75"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyecto_cuencas_pedagogicas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyecto_cuencas_pedagogicas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyecto_cuencas_pedagogicas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.872251, -19.583345, -64.333453, -16.453667]
---

# Cuencas Pedagógicas a nivel Bolivia en el marco del PNC_ 2017

El mapa muestra las 13 cuencas hidrográficas en el territorio nacional. El Programa Intercultural de Cuencas Pedagógicas se encuentra enmarcado el Plan Nacional de Cuencas (PNC) instrumento de planificación desde el cual se ejecutan proyectos de Gestión Integrada de Recursos Hídricos y Manejo Integral de Cuencas (GIRH/MIC). Este programa nace a partir de la necesidad de articular esfuerzos para impulsar la acción sobre temas críticos del agua y promover conocimiento a través de la investigación - acción entre comunidades, entidades públicas del gobierno central como locales y universidades. El programa tiene el objetivo de desarrollar y fortalecer capacidades de gestión solidaria, equitativa y sustentable del agua y los recursos naturales asociados en espacios territoriales de cuenca, mediante la interacción pedagógica e intercultural entre saberes locales y conocimientos académicos, con potencial de aprendizaje y recreación en otras cuencas. A escala 1:100.000

## Ficha técnica

- **Capa original:** `geonode:proyecto_cuencas_pedagogicas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_proyecto_cuencas_pedagogicas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyecto_cuencas_pedagogicas)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 13
- **Extensión WGS84:** `[-68.872251, -19.583345, -64.333453, -16.453667]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyecto_cuencas_pedagogicas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_proyecto_cuencas_pedagogicas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyecto_cuencas_pedagogicas`).
[^metadata]: Metadatos de geonode:proyecto_cuencas_pedagogicas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyecto_cuencas_pedagogicas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyecto_cuencas_pedagogicas/datapackage.json`).
