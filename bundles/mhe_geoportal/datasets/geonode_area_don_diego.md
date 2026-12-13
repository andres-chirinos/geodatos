---
type: "Dataset"
title: "Area_Don_Diego"
description: "Capa vectorial geonode:Area_Don_Diego de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mhe_geoportal"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_area_don_diego"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_area_don_diego)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_area_don_diego/metadata.json"
    title: "Metadatos de geonode:Area_Don_Diego en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_area_don_diego/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Area_Don_Diego"
    alt_label:
      - "geonode:Area_Don_Diego"
      - "geodatosbolivia_mhe_geoportal_geonode_area_don_diego"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_area_don_diego/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 455737
      sha256: "22c77a072e6e8d20d5352b5a2a1cdb628c7e147099f50e057c670ebd0d242761"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_area_don_diego/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3228007
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_area_don_diego/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 416896
      sha256: "6ecb2eec7c18607ed4d60b3008c065aa6857d7f78501fe0684ef559812e14319"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mhe_geoportal.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_area_don_diego/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_area_don_diego/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_area_don_diego/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.83463, -20.59629, -64.79045, -18.85742]
---

# Area_Don_Diego

Capa vectorial geonode:Area_Don_Diego de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Area_Don_Diego`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_area_don_diego`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_area_don_diego)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12910
- **Extensión WGS84:** `[-65.83463, -20.59629, -64.79045, -18.85742]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_area_don_diego/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_area_don_diego) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_area_don_diego`).
[^metadata]: Metadatos de geonode:Area_Don_Diego en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_area_don_diego/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_area_don_diego/datapackage.json`).
