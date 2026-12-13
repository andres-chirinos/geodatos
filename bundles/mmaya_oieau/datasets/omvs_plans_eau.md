---
type: "Dataset"
title: "OMVS_SW_plans d'eau"
description: "Capa vectorial omvs:Plans_eau de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_oieau"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_plans_eau"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_plans_eau)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_plans_eau/metadata.json"
    title: "Metadatos de omvs:Plans_eau en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_plans_eau/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OMVS_SW_plans d'eau"
    alt_label:
      - "omvs:Plans_eau"
      - "geodatosbolivia_mmaya_oieau_omvs_plans_eau"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_plans_eau/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 24640
      sha256: "867bdf423cf27fcf68a97e1638eb51ad0d80ca8db814d464892a1fc04a145972"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_plans_eau/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 42563
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_plans_eau/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23447
      sha256: "8c2185ca2c497b222634d653e2e1a5170b426f6c6ca3af17fd4e5bd40bbe3937"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_oieau.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_plans_eau/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_plans_eau/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_plans_eau/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-16.364648, 12.68167, -10.173696, 16.917704]
---

# OMVS_SW_plans d'eau

Capa vectorial omvs:Plans_eau de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `omvs:Plans_eau`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_omvs_plans_eau`](https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_plans_eau)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 23
- **Extensión WGS84:** `[-16.364648, 12.68167, -10.173696, 16.917704]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_plans_eau/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_plans_eau) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_plans_eau`).
[^metadata]: Metadatos de omvs:Plans_eau en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_plans_eau/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_plans_eau/datapackage.json`).
