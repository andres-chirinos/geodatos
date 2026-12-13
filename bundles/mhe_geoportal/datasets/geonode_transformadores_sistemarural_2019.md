---
type: "Dataset"
title: "Transformadores_SistemaRural_2019"
description: "Capa vectorial geonode:Transformadores_SistemaRural_2019 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mhe_geoportal"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_transformadores_sistemarural_2019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_transformadores_sistemarural_2019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transformadores_sistemarural_2019/metadata.json"
    title: "Metadatos de geonode:Transformadores_SistemaRural_2019 en geodatos"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Transformadores_SistemaRural_2019"
    alt_label:
      - "geonode:Transformadores_SistemaRural_2019"
      - "geodatosbolivia_mhe_geoportal_geonode_transformadores_sistemarural_2019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_transformadores_sistemarural_2019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 80055
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_transformadores_sistemarural_2019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 749219
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mhe_geoportal.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  coverage:
    spatial_bbox: [-180.0, -90.0, 180.0, 90.0]
---

# Transformadores_SistemaRural_2019

Capa vectorial geonode:Transformadores_SistemaRural_2019 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Transformadores_SistemaRural_2019`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_transformadores_sistemarural_2019`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_transformadores_sistemarural_2019)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2931
- **Extensión WGS84:** `[-180.0, -90.0, 180.0, 90.0]`

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_transformadores_sistemarural_2019) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_transformadores_sistemarural_2019`).
[^metadata]: Metadatos de geonode:Transformadores_SistemaRural_2019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transformadores_sistemarural_2019/metadata.json`).
