---
type: "Dataset"
title: "Plan Director de la Cuenca Río Grande - Límites_ Bolivia"
description: "El mapa muestra el límite del área de intervención de la Cuenca del Río Grande o Guapay, que es parte del Plan Director, tiene un área aproximada de 78.885,27 Km2, conformado por 5 departamentos: Cochabamba, Santa Cruz, Chuquisaca, Potosí y Oruro. Dato del Viceministerio de Recursos Hídricos y Rieg…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_limite_cuenca"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criogrande_limite_cuenca)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_limite_cuenca/metadata.json"
    title: "Metadatos de geonode:criogrande_limite_cuenca en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_limite_cuenca/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Río Grande - Límites_ Bolivia"
    alt_label:
      - "geonode:criogrande_limite_cuenca"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criogrande_limite_cuenca"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_limite_cuenca/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1305877
      sha256: "91a2dcc23a08aa0ff012eecc6754c02d5281479565ce8aa6426bcba4ca752ff0"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_limite_cuenca/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2518322
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_limite_cuenca/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 83294
      sha256: "45f4541540bfb7e0b275e519a5d57f75f770f82d7ba965bd4b67fd23fb45110e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_limite_cuenca/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_limite_cuenca/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_limite_cuenca/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.892401, -20.100009, -62.472788, -15.924169]
---

# Plan Director de la Cuenca Río Grande - Límites_ Bolivia

El mapa muestra el límite del área de intervención de la Cuenca del Río Grande o Guapay, que es parte del Plan Director, tiene un área aproximada de 78.885,27 Km2, conformado por 5 departamentos: Cochabamba, Santa Cruz, Chuquisaca, Potosí y Oruro. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017.

## Ficha técnica

- **Capa original:** `geonode:criogrande_limite_cuenca`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criogrande_limite_cuenca`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_limite_cuenca)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-66.892401, -20.100009, -62.472788, -15.924169]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_limite_cuenca/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criogrande_limite_cuenca) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_limite_cuenca`).
[^metadata]: Metadatos de geonode:criogrande_limite_cuenca en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_limite_cuenca/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_limite_cuenca/datapackage.json`).
