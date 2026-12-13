---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Residuos Sólidos_ Bolivia"
description: "El mapa muestra la georreferenciación e información relevante de los Programas de Residuos Sólidos del Plan Director de la Cuenca Lago Poopó, corresponde a tres municipios: Huanuni, Antequera y Pazña. Dato del Viceministerio de Recursos Hídricos y Riego a noviembre 2016."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_residuos_solidos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_residuos_solidos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_residuos_solidos/metadata.json"
    title: "Metadatos de geonode:cpoopo_residuos_solidos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_residuos_solidos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Residuos Sólidos_ Bolivia"
    alt_label:
      - "geonode:cpoopo_residuos_solidos"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_residuos_solidos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_residuos_solidos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3597
      sha256: "0c51989b155d85a8ca1998f033cc5eccdc06750811a72685807fb65b8b0693e8"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_residuos_solidos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1532
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_residuos_solidos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18316
      sha256: "bbf3911d4c1051b0b91ea9ffba7958521eb6b0125790f11c042c56093cf13a24"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_residuos_solidos/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_residuos_solidos/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_residuos_solidos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.918829, -18.596464, -66.825479, -18.280078]
---

# Plan Director Cuenca Lago Poopó - Residuos Sólidos_ Bolivia

El mapa muestra la georreferenciación e información relevante de los Programas de Residuos Sólidos del Plan Director de la Cuenca Lago Poopó, corresponde a tres municipios: Huanuni, Antequera y Pazña. Dato del Viceministerio de Recursos Hídricos y Riego a noviembre 2016.

## Ficha técnica

- **Capa original:** `geonode:cpoopo_residuos_solidos`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_residuos_solidos`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_residuos_solidos)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-66.918829, -18.596464, -66.825479, -18.280078]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_residuos_solidos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_residuos_solidos) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_residuos_solidos`).
[^metadata]: Metadatos de geonode:cpoopo_residuos_solidos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_residuos_solidos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_residuos_solidos/datapackage.json`).
