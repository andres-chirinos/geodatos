---
type: "Dataset"
title: "Centroides_EXT_IDTR_PER_III"
description: "Capa vectorial geonode:Centroides_EXT_IDTR_PER_III de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_centroides_ext_idtr_per_iii"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_centroides_ext_idtr_per_iii)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_centroides_ext_idtr_per_iii/metadata.json"
    title: "Metadatos de geonode:Centroides_EXT_IDTR_PER_III en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_centroides_ext_idtr_per_iii/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centroides_EXT_IDTR_PER_III"
    alt_label:
      - "geonode:Centroides_EXT_IDTR_PER_III"
      - "geodatosbolivia_mhe_geoportal_geonode_centroides_ext_idtr_per_iii"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_centroides_ext_idtr_per_iii/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 45524
      sha256: "ff3f22d0cede0111b244ca7fb7ff1ffd9fc6b220917988c2eb684f0349b10d40"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_centroides_ext_idtr_per_iii/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 316049
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_centroides_ext_idtr_per_iii/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 106247
      sha256: "729940a4f7ed9cb44080d579fc395b5174b2b00d678ed6d3d76470c19baaaf9b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_centroides_ext_idtr_per_iii/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_centroides_ext_idtr_per_iii/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_centroides_ext_idtr_per_iii/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.2813, -22.0453, -58.2805, -10.4269]
---

# Centroides_EXT_IDTR_PER_III

Capa vectorial geonode:Centroides_EXT_IDTR_PER_III de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Centroides_EXT_IDTR_PER_III`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_centroides_ext_idtr_per_iii`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_centroides_ext_idtr_per_iii)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 688
- **Extensión WGS84:** `[-69.2813, -22.0453, -58.2805, -10.4269]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_centroides_ext_idtr_per_iii/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_centroides_ext_idtr_per_iii) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_centroides_ext_idtr_per_iii`).
[^metadata]: Metadatos de geonode:Centroides_EXT_IDTR_PER_III en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_centroides_ext_idtr_per_iii/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_centroides_ext_idtr_per_iii/datapackage.json`).
