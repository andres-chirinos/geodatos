---
type: "Dataset"
title: "CARRASCO_BELGICA"
description: "Capa vectorial geonode:CARRASCO_BELGICA de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mhe_geoportal"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_carrasco_belgica"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_carrasco_belgica)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_carrasco_belgica/metadata.json"
    title: "Metadatos de geonode:CARRASCO_BELGICA en geodatos"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CARRASCO_BELGICA"
    alt_label:
      - "geonode:CARRASCO_BELGICA"
      - "geodatosbolivia_mhe_geoportal_geonode_carrasco_belgica"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_carrasco_belgica/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 32167
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_carrasco_belgica/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 99975
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mhe_geoportal.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# CARRASCO_BELGICA

Capa vectorial geonode:CARRASCO_BELGICA de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:CARRASCO_BELGICA`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_carrasco_belgica`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_carrasco_belgica)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 359

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_carrasco_belgica) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_carrasco_belgica`).
[^metadata]: Metadatos de geonode:CARRASCO_BELGICA en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_carrasco_belgica/metadata.json`).
