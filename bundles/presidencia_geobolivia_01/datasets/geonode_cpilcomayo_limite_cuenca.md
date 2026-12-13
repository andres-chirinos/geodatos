---
type: "Dataset"
title: "Plan Director Cuenca Río Pilcomayo - Límite de la Cuenca_ Bolivia"
description: "El mapa muestra el límite del área de intervención de la Cuenca del Río Pilcomayo ubicada en los departamentos: Oruro, Potosí, Chuquisaca y Tarija, con una superficie aproximada de 81.0149,82 Km2, a escala 1:250.000. Esta Cuenca es parte de la Cuenca Trinacional que comparten los países: Bolivia, A…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_limite_cuenca"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_limite_cuenca)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpilcomayo_limite_cuenca/metadata.json"
    title: "Metadatos de geonode:cpilcomayo_limite_cuenca en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpilcomayo_limite_cuenca/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pilcomayo - Límite de la Cuenca_ Bolivia"
    alt_label:
      - "geonode:cpilcomayo_limite_cuenca"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_limite_cuenca"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_limite_cuenca/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1062162
      sha256: "bd7124c8029b942843dec8355377167ff1d8c17d365de977354b21f636d899da"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_limite_cuenca/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2044454
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_limite_cuenca/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 68942
      sha256: "53c721e2121bd67746c97228088ba7b14b06d6bafa30b661bc700d45302d01d9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpilcomayo_limite_cuenca/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpilcomayo_limite_cuenca/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpilcomayo_limite_cuenca/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.006318, -22.454719, -62.421496, -18.701649]
---

# Plan Director Cuenca Río Pilcomayo - Límite de la Cuenca_ Bolivia

El mapa muestra el límite del área de intervención de la Cuenca del Río Pilcomayo ubicada en los departamentos: Oruro, Potosí, Chuquisaca y Tarija, con una superficie aproximada de 81.0149,82 Km2, a escala 1:250.000. Esta Cuenca es parte de la Cuenca Trinacional que comparten los países: Bolivia, Argentina y Paraguay, el río Pilcomayo es parte de la Cuenca del Plata. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2016.

## Ficha técnica

- **Capa original:** `geonode:cpilcomayo_limite_cuenca`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_limite_cuenca`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_limite_cuenca)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.006318, -22.454719, -62.421496, -18.701649]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpilcomayo_limite_cuenca/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_limite_cuenca) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_limite_cuenca`).
[^metadata]: Metadatos de geonode:cpilcomayo_limite_cuenca en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpilcomayo_limite_cuenca/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpilcomayo_limite_cuenca/datapackage.json`).
