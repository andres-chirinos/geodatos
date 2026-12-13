---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Residuos Sólidos, Bolivia"
description: "Georreferenciación e información relevante de los Programas de Residuos Sólidos del Plan Director de la Cuenca Lago Poopó, corresponde a tres municipios: Huanuni, Antequera y Pazña. Dato del Viceministerio de Recursos Hídricos y Riego a noviembre 2016."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_residuos_solidos_c83c7cf3"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_residuos_solidos_c83c7cf3)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_residuos_solidos_c83c7cf3/metadata.json"
    title: "Metadatos de geonode:cpoopo_residuos_solidos_c83c7cf3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_residuos_solidos_c83c7cf3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Residuos Sólidos, Bolivia"
    alt_label:
      - "geonode:cpoopo_residuos_solidos_c83c7cf3"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_residuos_solidos_c83c7cf3"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_residuos_solidos_c83c7cf3/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3750
      sha256: "c50162b867eba9a1e7ddfdf39b93ed653751bbd51a7067b5645d7a3f808d7def"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_residuos_solidos_c83c7cf3/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1571
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_residuos_solidos_c83c7cf3/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18316
      sha256: "bbf3911d4c1051b0b91ea9ffba7958521eb6b0125790f11c042c56093cf13a24"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_residuos_solidos_c83c7cf3/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_residuos_solidos_c83c7cf3/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_residuos_solidos_c83c7cf3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.918829, -18.596464, -66.825479, -18.280078]
---

# Plan Director Cuenca Lago Poopó - Residuos Sólidos, Bolivia

Georreferenciación e información relevante de los Programas de Residuos Sólidos del Plan Director de la Cuenca Lago Poopó, corresponde a tres municipios: Huanuni, Antequera y Pazña. Dato del Viceministerio de Recursos Hídricos y Riego a noviembre 2016.

## Ficha técnica

- **Capa original:** `geonode:cpoopo_residuos_solidos_c83c7cf3`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_residuos_solidos_c83c7cf3`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_residuos_solidos_c83c7cf3)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-66.918829, -18.596464, -66.825479, -18.280078]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_residuos_solidos_c83c7cf3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_residuos_solidos_c83c7cf3) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_residuos_solidos_c83c7cf3`).
[^metadata]: Metadatos de geonode:cpoopo_residuos_solidos_c83c7cf3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_residuos_solidos_c83c7cf3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_residuos_solidos_c83c7cf3/datapackage.json`).
