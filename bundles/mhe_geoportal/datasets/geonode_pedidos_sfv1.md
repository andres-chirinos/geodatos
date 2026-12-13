---
type: "Dataset"
title: "PEDIDOS_SFV1"
description: "Capa vectorial geonode:PEDIDOS_SFV1 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mhe_geoportal"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_pedidos_sfv1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_pedidos_sfv1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_pedidos_sfv1/metadata.json"
    title: "Metadatos de geonode:PEDIDOS_SFV1 en geodatos"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "PEDIDOS_SFV1"
    alt_label:
      - "geonode:PEDIDOS_SFV1"
      - "geodatosbolivia_mhe_geoportal_geonode_pedidos_sfv1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_pedidos_sfv1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 337362
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_pedidos_sfv1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2168201
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mhe_geoportal.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# PEDIDOS_SFV1

Capa vectorial geonode:PEDIDOS_SFV1 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:PEDIDOS_SFV1`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_pedidos_sfv1`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_pedidos_sfv1)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5707

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_pedidos_sfv1) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_pedidos_sfv1`).
[^metadata]: Metadatos de geonode:PEDIDOS_SFV1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_pedidos_sfv1/metadata.json`).
