---
type: "Dataset"
title: "Plan Director Cuenca Río Bermejo - Proyectos Manejo Integral de Cuenca (GIRH/MIC)_ Bolivia"
description: "El mapa muestra los 2 proyectos de Gestión Integral de Recursos Hídricos, Manejo Integral de Cuenca (GIRH/MIC) en la Cuenca del Río Bermejo en el departamento de Tarija. Relacionados a: Restauración Ambiental, Protección Pluvial, Encauce y Manejo Integral. Información obtenida del Viceministerio de…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_proyecto_mic"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_proyecto_mic)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_proyecto_mic/metadata.json"
    title: "Metadatos de geonode:cbermejo_proyecto_mic en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_proyecto_mic/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Bermejo - Proyectos Manejo Integral de Cuenca (GIRH/MIC)_ Bolivia"
    alt_label:
      - "geonode:cbermejo_proyecto_mic"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_proyecto_mic"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_proyecto_mic/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 17930
      sha256: "27d57933d4ac67353ef8d135eb79b99b99206d3bc3b384934ecf32e8cd941645"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_proyecto_mic/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26895
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_proyecto_mic/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23549
      sha256: "3ba9bc16e44a08c6fe9c91e6df5dc6898187becb33ccbd6b458b9ea819f84ce3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_proyecto_mic/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_proyecto_mic/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_proyecto_mic/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.862914, -22.020108, -64.678853, -21.426838]
---

# Plan Director Cuenca Río Bermejo - Proyectos Manejo Integral de Cuenca (GIRH/MIC)_ Bolivia

El mapa muestra los 2 proyectos de Gestión Integral de Recursos Hídricos, Manejo Integral de Cuenca (GIRH/MIC) en la Cuenca del Río Bermejo en el departamento de Tarija. Relacionados a: Restauración Ambiental, Protección Pluvial, Encauce y Manejo Integral. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2016.

## Ficha técnica

- **Capa original:** `geonode:cbermejo_proyecto_mic`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_proyecto_mic`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_proyecto_mic)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-64.862914, -22.020108, -64.678853, -21.426838]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_proyecto_mic/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_proyecto_mic) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_proyecto_mic`).
[^metadata]: Metadatos de geonode:cbermejo_proyecto_mic en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_proyecto_mic/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_proyecto_mic/datapackage.json`).
