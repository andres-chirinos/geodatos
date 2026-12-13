---
type: "Dataset"
title: "ptas_poopo"
description: "Capa vectorial geonode:ptas_poopo de Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_siarh_2"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_ptas_poopo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_ptas_poopo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ptas_poopo/metadata.json"
    title: "Metadatos de geonode:ptas_poopo en geodatos"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ptas_poopo"
    alt_label:
      - "geonode:ptas_poopo"
      - "geodatosbolivia_mmaya_siarh_2_geonode_ptas_poopo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_ptas_poopo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14079
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_ptas_poopo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6418
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_siarh_2.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# ptas_poopo

Capa vectorial geonode:ptas_poopo de Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:ptas_poopo`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_ptas_poopo`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_ptas_poopo)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 18

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_ptas_poopo) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_ptas_poopo`).
[^metadata]: Metadatos de geonode:ptas_poopo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ptas_poopo/metadata.json`).
