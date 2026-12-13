---
type: "Dataset"
title: "CAF_3_Puntos_intake_RoR"
description: "Capa vectorial geonode:CAF_3_Puntos_intake_RoR de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_caf_3_puntos_intake_ror"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_caf_3_puntos_intake_ror)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caf_3_puntos_intake_ror/metadata.json"
    title: "Metadatos de geonode:CAF_3_Puntos_intake_RoR en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caf_3_puntos_intake_ror/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CAF_3_Puntos_intake_RoR"
    alt_label:
      - "geonode:CAF_3_Puntos_intake_RoR"
      - "geodatosbolivia_mhe_geoportal_geonode_caf_3_puntos_intake_ror"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_caf_3_puntos_intake_ror/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 17863
      sha256: "9b98b227f11c46aef23865e65e6b1f7e5fef3c063b09360ee7f992cde9cc27cf"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_caf_3_puntos_intake_ror/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 77377
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_caf_3_puntos_intake_ror/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 47373
      sha256: "c7f8516f92ed9238aef04ce9db6c282126576b63ac77369efeebfbf7fbf73b3f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caf_3_puntos_intake_ror/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caf_3_puntos_intake_ror/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caf_3_puntos_intake_ror/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.10625, -22.194028, -63.529677, -13.901806]
---

# CAF_3_Puntos_intake_RoR

Capa vectorial geonode:CAF_3_Puntos_intake_RoR de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:CAF_3_Puntos_intake_RoR`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_caf_3_puntos_intake_ror`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_caf_3_puntos_intake_ror)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 147
- **Extensión WGS84:** `[-69.10625, -22.194028, -63.529677, -13.901806]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caf_3_puntos_intake_ror/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_caf_3_puntos_intake_ror) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_caf_3_puntos_intake_ror`).
[^metadata]: Metadatos de geonode:CAF_3_Puntos_intake_RoR en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caf_3_puntos_intake_ror/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caf_3_puntos_intake_ror/datapackage.json`).
