---
type: "Dataset"
title: "levpuntocontrol"
description: "Capa vectorial levantamiento:levpuntocontrolCatastro de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_levantamiento_levpuntocontrolcatastro"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_levantamiento_levpuntocontrolcatastro)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/levantamiento_levpuntocontrolcatastro/metadata.json"
    title: "Metadatos de levantamiento:levpuntocontrolCatastro en geodatos"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "levpuntocontrol"
    alt_label:
      - "levantamiento:levpuntocontrolCatastro"
      - "geodatosbolivia_lapaz_sit_alt_levantamiento_levpuntocontrolcatastro"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_levantamiento_levpuntocontrolcatastro/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3021006
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_levantamiento_levpuntocontrolcatastro/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24371589
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  coverage:
    spatial_bbox: [-68.131624, -16.550634, -68.023467, -16.472685]
---

# levpuntocontrol

Capa vectorial levantamiento:levpuntocontrolCatastro de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `levantamiento:levpuntocontrolCatastro`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_levantamiento_levpuntocontrolcatastro`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_levantamiento_levpuntocontrolcatastro)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 36519
- **Extensión WGS84:** `[-68.131624, -16.550634, -68.023467, -16.472685]`

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_levantamiento_levpuntocontrolcatastro) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_levantamiento_levpuntocontrolcatastro`).
[^metadata]: Metadatos de levantamiento:levpuntocontrolCatastro en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/levantamiento_levpuntocontrolcatastro/metadata.json`).
