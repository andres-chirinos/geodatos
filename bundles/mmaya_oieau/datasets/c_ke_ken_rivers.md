---
type: "Dataset"
title: "KE_SW_Rivers"
description: "Capa vectorial c_ke:KEN_Rivers de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_ke_ken_rivers"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_ke_ken_rivers)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_ken_rivers/metadata.json"
    title: "Metadatos de c_ke:KEN_Rivers en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_ken_rivers/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-21T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "KE_SW_Rivers"
    alt_label:
      - "c_ke:KEN_Rivers"
      - "geodatosbolivia_mmaya_oieau_c_ke_ken_rivers"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_ke_ken_rivers/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4494757
      sha256: "191e6ad9fb25a24f535d063b95f8bb14c0faea51d6272624b2d81ea73c9b8a31"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_ke_ken_rivers/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13440640
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_ke_ken_rivers/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1399920
      sha256: "8959cda55fe383ab32f5644a06f51b00e791f2f2b10aed1d77e2bc1224889dce"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_ken_rivers/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_ken_rivers/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_ken_rivers/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [33.944183, -4.65238, 41.843657, 5.473636]
---

# KE_SW_Rivers

Capa vectorial c_ke:KEN_Rivers de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_ke:KEN_Rivers`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_ke_ken_rivers`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_ke_ken_rivers)[^archive]
- **Fecha de archivado:** `2026-05-21`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 13914
- **Extensión WGS84:** `[33.944183, -4.65238, 41.843657, 5.473636]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_ken_rivers/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_ke_ken_rivers) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_ke_ken_rivers`).
[^metadata]: Metadatos de c_ke:KEN_Rivers en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_ken_rivers/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_ken_rivers/datapackage.json`).
