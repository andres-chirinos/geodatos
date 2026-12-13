---
type: "Dataset"
title: "Plan Director Cuenca Río Bermejo - Límite de la Cuenca, Bolivia"
description: "Información geoespacial del límite del área de intervención de la Cuenca del Río Bermejo ubicada en el Departamento de Tarija, a escala 1:250.000, con una superficie aproximada de 10 732.74 Km2, formada por dos grandes ríos: Bermejo y Grande. Esta Cuenca es parte de la Cuenca Binacional entre Boliv…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cbermejo_limite_cuenca_bfc29784"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cbermejo_limite_cuenca_bfc29784)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cbermejo_limite_cuenca_bfc29784/metadata.json"
    title: "Metadatos de geonode:cbermejo_limite_cuenca_bfc29784 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cbermejo_limite_cuenca_bfc29784/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Bermejo - Límite de la Cuenca, Bolivia"
    alt_label:
      - "geonode:cbermejo_limite_cuenca_bfc29784"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cbermejo_limite_cuenca_bfc29784"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cbermejo_limite_cuenca_bfc29784/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 269763
      sha256: "b6239ac9cb39c8bb92a1d7996392b44f18f6a38c78e0362c68b8c0cefe52d3f8"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cbermejo_limite_cuenca_bfc29784/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 520287
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cbermejo_limite_cuenca_bfc29784/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 51210
      sha256: "b76392e6154b8f844878d0dd02214f0e688d6ba218c97c9bbcafbecf3fc08fd4"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cbermejo_limite_cuenca_bfc29784/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cbermejo_limite_cuenca_bfc29784/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cbermejo_limite_cuenca_bfc29784/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.057329, -22.88018, -63.802915, -21.213589]
---

# Plan Director Cuenca Río Bermejo - Límite de la Cuenca, Bolivia

Información geoespacial del límite del área de intervención de la Cuenca del Río Bermejo ubicada en el Departamento de Tarija, a escala 1:250.000, con una superficie aproximada de 10 732.74 Km2, formada por dos grandes ríos: Bermejo y Grande. Esta Cuenca es parte de la Cuenca Binacional entre Bolivia y Argentina, que forma parte del sistema de La Plata y tiene una longitud de 1300 km en un área de 123 000 km2, de los cuales 90% corresponden a la Argentina y 10% a Bolivia. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2016.

## Ficha técnica

- **Capa original:** `geonode:cbermejo_limite_cuenca_bfc29784`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cbermejo_limite_cuenca_bfc29784`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cbermejo_limite_cuenca_bfc29784)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.057329, -22.88018, -63.802915, -21.213589]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cbermejo_limite_cuenca_bfc29784/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cbermejo_limite_cuenca_bfc29784) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cbermejo_limite_cuenca_bfc29784`).
[^metadata]: Metadatos de geonode:cbermejo_limite_cuenca_bfc29784 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cbermejo_limite_cuenca_bfc29784/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cbermejo_limite_cuenca_bfc29784/datapackage.json`).
