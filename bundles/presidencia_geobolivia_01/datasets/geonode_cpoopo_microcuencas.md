---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Cuencas Nivel 5_ Bolivia"
description: "El mapa muestra las cuencas hidrográficas nivel 5 en la cuenca del Lago Poopó, que es parte del Plan Director. Dato del Viceministerio de Recursos Hídricos y Riego a marzo 2018."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_microcuencas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_microcuencas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_microcuencas/metadata.json"
    title: "Metadatos de geonode:cpoopo_microcuencas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_microcuencas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Cuencas Nivel 5_ Bolivia"
    alt_label:
      - "geonode:cpoopo_microcuencas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_microcuencas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_microcuencas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 496639
      sha256: "9586c8263f41453dae90649da8389a90ce2f972438184957d92e010052bfd11c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_microcuencas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1145907
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_microcuencas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 130114
      sha256: "c0790c94f71b4cee125fd07efd7c6383cca0449e0e2813c790bfe750fa8aa9d5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_microcuencas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_microcuencas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_microcuencas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.063776, -20.015099, -66.343821, -17.134192]
---

# Plan Director Cuenca Lago Poopó - Cuencas Nivel 5_ Bolivia

El mapa muestra las cuencas hidrográficas nivel 5 en la cuenca del Lago Poopó, que es parte del Plan Director. Dato del Viceministerio de Recursos Hídricos y Riego a marzo 2018.

## Ficha técnica

- **Capa original:** `geonode:cpoopo_microcuencas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_microcuencas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_microcuencas)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 26
- **Extensión WGS84:** `[-68.063776, -20.015099, -66.343821, -17.134192]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_microcuencas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_microcuencas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_microcuencas`).
[^metadata]: Metadatos de geonode:cpoopo_microcuencas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_microcuencas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_microcuencas/datapackage.json`).
