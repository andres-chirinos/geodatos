---
type: "Dataset"
title: "FR_AD_EPCI"
description: "Capa vectorial c_spea:t_adreg_epci de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_spea_t_adreg_epci"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_spea_t_adreg_epci)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_t_adreg_epci/metadata.json"
    title: "Metadatos de c_spea:t_adreg_epci en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_t_adreg_epci/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-24T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "FR_AD_EPCI"
    alt_label:
      - "c_spea:t_adreg_epci"
      - "geodatosbolivia_mmaya_oieau_c_spea_t_adreg_epci"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_spea_t_adreg_epci/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 231854940
      sha256: "310539ae37f706591d43a8fc7fc082a724fb16754d585c63a931433305218599"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_spea_t_adreg_epci/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 911852758
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_spea_t_adreg_epci/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24280096
      sha256: "d375f311edf6f9ad8022dcbfae086fca857dcfe2553b340d4ec973615e12fa32"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_t_adreg_epci/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_t_adreg_epci/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_t_adreg_epci/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-61.809839, -21.389631, 55.836654, 51.089152]
---

# FR_AD_EPCI

Capa vectorial c_spea:t_adreg_epci de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_spea:t_adreg_epci`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_spea_t_adreg_epci`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_spea_t_adreg_epci)[^archive]
- **Fecha de archivado:** `2026-04-24`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 36261
- **Extensión WGS84:** `[-61.809839, -21.389631, 55.836654, 51.089152]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_t_adreg_epci/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_spea_t_adreg_epci) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_spea_t_adreg_epci`).
[^metadata]: Metadatos de c_spea:t_adreg_epci en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_t_adreg_epci/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_spea_t_adreg_epci/datapackage.json`).
