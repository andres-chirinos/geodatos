---
type: "Dataset"
title: "Principales sistemas eléctricos en Bolivia_2002"
description: "El presente mapa muestra los sistemas de generación y transmisión de electricidad que incorpora centrales de generación (Termoeléctricas e Hidroeléctricas). existen operando a nivel nacional 22 plantas termoelectricas y 10 hidroelectricas, las cuales transportan electricidad utilizando aproximadame…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_principalessistemaselectricos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_principalessistemaselectricos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_principalessistemaselectricos/metadata.json"
    title: "Metadatos de geonode:principalessistemaselectricos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_principalessistemaselectricos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Principales sistemas eléctricos en Bolivia_2002"
    alt_label:
      - "geonode:principalessistemaselectricos"
      - "geodatosbolivia_presidencia_geobolivia_geonode_principalessistemaselectricos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_principalessistemaselectricos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4891
      sha256: "59eb11fb86d43c233d251ce6ae4bb7e5348e020a63ac0ec98f65041ef569226d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_principalessistemaselectricos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 14087
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_principalessistemaselectricos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21197
      sha256: "2646505fe21d99490033be71792d073eacc4272990bf2659b9164f49d6a7b602"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_principalessistemaselectricos/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_principalessistemaselectricos/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_principalessistemaselectricos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.820438, -22.677076, -62.840848, -10.916104]
---

# Principales sistemas eléctricos en Bolivia_2002

El presente mapa muestra los sistemas de generación y transmisión de electricidad que incorpora centrales de generación (Termoeléctricas e Hidroeléctricas). existen operando a nivel nacional 22 plantas termoelectricas y 10 hidroelectricas, las cuales transportan electricidad utilizando aproximadamente 36 estaciones de transformación distribuidas a lo largo del territorio. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:principalessistemaselectricos`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_principalessistemaselectricos`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_principalessistemaselectricos)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 55
- **Extensión WGS84:** `[-68.820438, -22.677076, -62.840848, -10.916104]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_principalessistemaselectricos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_principalessistemaselectricos) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_principalessistemaselectricos`).
[^metadata]: Metadatos de geonode:principalessistemaselectricos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_principalessistemaselectricos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_principalessistemaselectricos/datapackage.json`).
