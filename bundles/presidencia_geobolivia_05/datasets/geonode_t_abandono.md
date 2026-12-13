---
type: "Dataset"
title: "Tasa de abandono intra anual por año de escolaridad 2000_2023"
description: "El indicador muestra el porcentaje de estudiantes que se matricularon en un año de escolaridad y lo abandonaron antes de que la gestión finalice. Este abandono no debe considerarse permanente ya que, en futuras gestiones, estos estudiantes son susceptibles de reinscribirse al mismo año de escolarid…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_t_abandono"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_t_abandono)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_t_abandono/metadata.json"
    title: "Metadatos de geonode:t_abandono en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_t_abandono/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tasa de abandono intra anual por año de escolaridad 2000_2023"
    alt_label:
      - "geonode:t_abandono"
      - "geodatosbolivia_presidencia_geobolivia_geonode_t_abandono"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_t_abandono/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2474836
      sha256: "b4b9fcb33271fe21f79e951948ae767e2f3c5298dec6089143914a35d345dc0d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_t_abandono/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5076814
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_t_abandono/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 217817
      sha256: "2f76bbd1679e2d4886e4dc1f75daa7b896daeb89993d0bc60cccc025bde5e4a0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_t_abandono/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_t_abandono/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_t_abandono/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644825, -22.906568, -57.454433, -9.669631]
---

# Tasa de abandono intra anual por año de escolaridad 2000_2023

El indicador muestra el porcentaje de estudiantes que se matricularon en un año de escolaridad y lo abandonaron antes de que la gestión finalice. Este abandono no debe considerarse permanente ya que, en futuras gestiones, estos estudiantes son susceptibles de reinscribirse al mismo año de escolaridad que abandonaron. Este abandono es diferente del abandono interanual, porque este último mide el porcentaje de estudiantes que se retiran entre una gestión escolar y otra.Dados los niveles de desagregación del indicador, es posible realizar una aproximación a las edades, años de escolaridad y niveles donde se presentan los principales obstáculos en el normal desarrollo de los itinerarios escolares. La disminución en el valor del indicador se traduce en una mejora de las condiciones de progresión y permanencia de los estudiantes.

## Ficha técnica

- **Capa original:** `geonode:t_abandono`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_t_abandono`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_t_abandono)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.644825, -22.906568, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_t_abandono/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_t_abandono) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_t_abandono`).
[^metadata]: Metadatos de geonode:t_abandono en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_t_abandono/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_t_abandono/datapackage.json`).
