---
type: "Dataset"
title: "Plan Director de la Cuenca Río Grande - límites Bolivia"
description: "Información geoespacial del límite del área de intervención de la Cuenca del Río Grande o Guapay, que es parte del Plan Director, tiene un área aproximada de 78.885,27 Km2, conformado por 5 departamentos: Cochabamba, Santa Cruz, Chuquisaca, Potosí y Oruro. Dato del Viceministerio de Recursos Hídric…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criogrande_limite_cuenca_c1ccb5ec"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criogrande_limite_cuenca_c1ccb5ec)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criogrande_limite_cuenca_c1ccb5ec/metadata.json"
    title: "Metadatos de geonode:criogrande_limite_cuenca_c1ccb5ec en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criogrande_limite_cuenca_c1ccb5ec/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Río Grande - límites Bolivia"
    alt_label:
      - "geonode:criogrande_limite_cuenca_c1ccb5ec"
      - "geodatosbolivia_planificacion_geobolivia_geonode_criogrande_limite_cuenca_c1ccb5ec"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criogrande_limite_cuenca_c1ccb5ec/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1237611
      sha256: "604906b5b5281bc31139e51a0c7e94621edf8c76087fda295d4eb0073586dbdc"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criogrande_limite_cuenca_c1ccb5ec/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2518335
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criogrande_limite_cuenca_c1ccb5ec/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 83294
      sha256: "45f4541540bfb7e0b275e519a5d57f75f770f82d7ba965bd4b67fd23fb45110e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criogrande_limite_cuenca_c1ccb5ec/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criogrande_limite_cuenca_c1ccb5ec/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criogrande_limite_cuenca_c1ccb5ec/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.892401, -20.100009, -62.472788, -15.924169]
---

# Plan Director de la Cuenca Río Grande - límites Bolivia

Información geoespacial del límite del área de intervención de la Cuenca del Río Grande o Guapay, que es parte del Plan Director, tiene un área aproximada de 78.885,27 Km2, conformado por 5 departamentos: Cochabamba, Santa Cruz, Chuquisaca, Potosí y Oruro. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017.

## Ficha técnica

- **Capa original:** `geonode:criogrande_limite_cuenca_c1ccb5ec`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_criogrande_limite_cuenca_c1ccb5ec`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criogrande_limite_cuenca_c1ccb5ec)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-66.892401, -20.100009, -62.472788, -15.924169]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criogrande_limite_cuenca_c1ccb5ec/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criogrande_limite_cuenca_c1ccb5ec) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criogrande_limite_cuenca_c1ccb5ec`).
[^metadata]: Metadatos de geonode:criogrande_limite_cuenca_c1ccb5ec en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criogrande_limite_cuenca_c1ccb5ec/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criogrande_limite_cuenca_c1ccb5ec/datapackage.json`).
