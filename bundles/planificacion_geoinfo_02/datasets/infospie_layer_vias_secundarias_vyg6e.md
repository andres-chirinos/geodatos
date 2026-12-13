---
type: "Dataset"
title: "Vías secundarias"
description: "El mapa presenta la distribución geográfica de las vías secundarias en el territorio nacional de transitabilidad, uniendo las cabeceras municipales entre sí y que conectan con una carretera primaria."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vias_secundarias_vyg6e"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vias_secundarias_vyg6e)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vias_secundarias_vyg6e/metadata.json"
    title: "Metadatos de infospie:layer_vias_secundarias_vyg6e en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vias_secundarias_vyg6e/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vías secundarias"
    alt_label:
      - "infospie:layer_vias_secundarias_vyg6e"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_vias_secundarias_vyg6e"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vias_secundarias_vyg6e/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12456106
      sha256: "3953a2ffc4781c8ad72c081ecc4554e3b23377afdea4e5f328f663a1f1208111"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vias_secundarias_vyg6e/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 41290854
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vias_secundarias_vyg6e/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3785001
      sha256: "04ab74cfbc79d79d86e80ae213c04be5988b61eb0f3095ebddf125181cafaa80"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vias_secundarias_vyg6e/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vias_secundarias_vyg6e/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vias_secundarias_vyg6e/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.616746, -22.880832, -57.484357, -10.058502]
---

# Vías secundarias

El mapa presenta la distribución geográfica de las vías secundarias en el territorio nacional de transitabilidad, uniendo las cabeceras municipales entre sí y que conectan con una carretera primaria.

## Ficha técnica

- **Capa original:** `infospie:layer_vias_secundarias_vyg6e`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_vias_secundarias_vyg6e`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vias_secundarias_vyg6e)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5516
- **Extensión WGS84:** `[-69.616746, -22.880832, -57.484357, -10.058502]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vias_secundarias_vyg6e/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vias_secundarias_vyg6e) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vias_secundarias_vyg6e`).
[^metadata]: Metadatos de infospie:layer_vias_secundarias_vyg6e en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vias_secundarias_vyg6e/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vias_secundarias_vyg6e/datapackage.json`).
