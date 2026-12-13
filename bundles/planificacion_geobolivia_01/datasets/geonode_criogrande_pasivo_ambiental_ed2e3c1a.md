---
type: "Dataset"
title: "Plan Director de la Cuenca Río Grande - Pasivos Ambientales, Bolivia"
description: "Cobertura con información georreferenciada de los pasivos ambientales ubicadas en el área del Plan Director de la Cuenca del Río Grande producto de la actividad minera. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criogrande_pasivo_ambiental_ed2e3c1a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criogrande_pasivo_ambiental_ed2e3c1a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criogrande_pasivo_ambiental_ed2e3c1a/metadata.json"
    title: "Metadatos de geonode:criogrande_pasivo_ambiental_ed2e3c1a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criogrande_pasivo_ambiental_ed2e3c1a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Río Grande - Pasivos Ambientales, Bolivia"
    alt_label:
      - "geonode:criogrande_pasivo_ambiental_ed2e3c1a"
      - "geodatosbolivia_planificacion_geobolivia_geonode_criogrande_pasivo_ambiental_ed2e3c1a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criogrande_pasivo_ambiental_ed2e3c1a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7819
      sha256: "ed7aade0f6b24e61acdccbd88fd7a86e3798c33f0551aeab36a45ca7b9aea303"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criogrande_pasivo_ambiental_ed2e3c1a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 32426
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criogrande_pasivo_ambiental_ed2e3c1a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23570
      sha256: "dabf3678421c7c1c40c703cf60cf561a0a2e219d11d2606857509940277247d9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criogrande_pasivo_ambiental_ed2e3c1a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criogrande_pasivo_ambiental_ed2e3c1a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criogrande_pasivo_ambiental_ed2e3c1a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.784814, -18.681183, -66.375744, -18.075719]
---

# Plan Director de la Cuenca Río Grande - Pasivos Ambientales, Bolivia

Cobertura con información georreferenciada de los pasivos ambientales ubicadas en el área del Plan Director de la Cuenca del Río Grande producto de la actividad minera. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017.

## Ficha técnica

- **Capa original:** `geonode:criogrande_pasivo_ambiental_ed2e3c1a`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_criogrande_pasivo_ambiental_ed2e3c1a`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criogrande_pasivo_ambiental_ed2e3c1a)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 113
- **Extensión WGS84:** `[-66.784814, -18.681183, -66.375744, -18.075719]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criogrande_pasivo_ambiental_ed2e3c1a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criogrande_pasivo_ambiental_ed2e3c1a) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criogrande_pasivo_ambiental_ed2e3c1a`).
[^metadata]: Metadatos de geonode:criogrande_pasivo_ambiental_ed2e3c1a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criogrande_pasivo_ambiental_ed2e3c1a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criogrande_pasivo_ambiental_ed2e3c1a/datapackage.json`).
