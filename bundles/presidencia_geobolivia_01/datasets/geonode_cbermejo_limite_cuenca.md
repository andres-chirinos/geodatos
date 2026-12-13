---
type: "Dataset"
title: "Plan Director Cuenca Río Bermejo - Límite de la Cuenca_ Bolivia"
description: "El mapa muestra el límite del área de intervención de la Cuenca del Río Bermejo ubicada en el Departamento de Tarija, a escala 1:250.000, con una superficie aproximada de 10 732.74 Km2, formada por dos grandes ríos: Bermejo y Grande. Esta Cuenca es parte de la Cuenca Binacional entre Bolivia y Arge…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_limite_cuenca"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_limite_cuenca)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_limite_cuenca/metadata.json"
    title: "Metadatos de geonode:cbermejo_limite_cuenca en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_limite_cuenca/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Bermejo - Límite de la Cuenca_ Bolivia"
    alt_label:
      - "geonode:cbermejo_limite_cuenca"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_limite_cuenca"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_limite_cuenca/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 272373
      sha256: "1b1306ec91b3c3477adce16f096adb57499ee9be0c8db4cf82a577c9fe4a0bad"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_limite_cuenca/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 520274
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_limite_cuenca/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 51210
      sha256: "b76392e6154b8f844878d0dd02214f0e688d6ba218c97c9bbcafbecf3fc08fd4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_limite_cuenca/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_limite_cuenca/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_limite_cuenca/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.057329, -22.88018, -63.802915, -21.213589]
---

# Plan Director Cuenca Río Bermejo - Límite de la Cuenca_ Bolivia

El mapa muestra el límite del área de intervención de la Cuenca del Río Bermejo ubicada en el Departamento de Tarija, a escala 1:250.000, con una superficie aproximada de 10 732.74 Km2, formada por dos grandes ríos: Bermejo y Grande. Esta Cuenca es parte de la Cuenca Binacional entre Bolivia y Argentina, que forma parte del sistema de La Plata y tiene una longitud de 1300 km en un área de 123 000 km2, de los cuales 90% corresponden a la Argentina y 10% a Bolivia. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2016.

## Ficha técnica

- **Capa original:** `geonode:cbermejo_limite_cuenca`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_limite_cuenca`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_limite_cuenca)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.057329, -22.88018, -63.802915, -21.213589]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_limite_cuenca/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_limite_cuenca) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_limite_cuenca`).
[^metadata]: Metadatos de geonode:cbermejo_limite_cuenca en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_limite_cuenca/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_limite_cuenca/datapackage.json`).
